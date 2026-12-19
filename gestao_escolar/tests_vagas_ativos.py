from unittest.mock import patch

from django.contrib.auth.models import Group, User
from django.urls import reverse

from .models import Alunos, Matriculas, Remanejamento, TiposRemanejamentos, Turmas
from .tests_resumo_turmas import DadosDeTurmas
from .views.resumo_turmas import resumir_turmas


class VagasPorAlunosAtivosTests(DadosDeTurmas):
    """Regra decidida em 18/12/2026: vagas e ocupação valem por alunos ativos."""

    def setUp(self):
        self.tipos = {n: TiposRemanejamentos.objects.create(nome=n, description='x')
                      for n in ('Desistente/Evasão Escolar', 'Transferido', 'Mudança de Turma')}

    def nova(self, turma, nome, **campos):
        aluno = Alunos.objects.create(nome_completo=nome, sexo=self.sexos['Feminino'],
                                      etnia=self.etnias['Indigena'], nacionalidade=self.nac)
        return Matriculas.objects.create(aluno=aluno, turma=turma, camisa_tamanho=self.camisas['P'], **campos)

    def resumo(self):
        info, totais, _ = resumir_turmas(Turmas.objects.filter(escola=self.escola, ano_letivo=self.ano))
        return {i['nome']: i for i in info}, totais

    def test_vagas_livres_descontam_so_os_ativos(self):
        # 1B: 5 vagas, 1 matrícula antiga + 4 novas = 5 matrículas, 3 saídas, 2 ativos
        self.nova(self.t2, 'Desistente', desistente=True)
        self.nova(self.t2, 'Transferido', transferido=True)
        saiu = self.nova(self.t2, 'Saída registrada')
        self.nova(self.t2, 'Ativo')
        Remanejamento.objects.create(tipo=self.tipos['Transferido'], aluno=saiu, description='x')
        turmas, totais = self.resumo()
        t = turmas['1B']
        self.assertEqual((t['matriculas'], t['saidas'], t['ativos']), (5, 3, 2))
        self.assertEqual(t['vagas_disponiveis'], 3)   # antes: 0 (5 vagas - 5 matrículas)
        self.assertEqual(t['ocupacao'], 40)
        # 1A: 10 - 3 = 7; 1B: 3; Vazia: 7
        self.assertEqual(totais['vagas_disponiveis_total'], 17)

    def test_nao_usa_o_campo_gravado_vagas_disponiveis(self):
        Turmas.objects.filter(pk=self.t1.pk).update(vagas_disponiveis=0)
        turmas, _ = self.resumo()
        self.assertEqual(turmas['1A']['vagas_disponiveis'], 7)

    def test_turma_acima_do_limite_nao_fica_negativa_nem_empresta_vagas(self):
        for i in range(6):
            self.nova(self.t2, f'Excedente {i}')   # 7 ativos em 5 vagas
        turmas, totais = self.resumo()
        self.assertEqual(turmas['1B']['vagas_disponiveis'], 0)
        self.assertEqual(turmas['1B']['ocupacao'], 140)
        self.assertEqual(totais['vagas_disponiveis_total'], 7 + 0 + 7)

    def test_remanejados_para_outra_turma_sao_informados_e_nao_sao_saida(self):
        matricula = self.nova(self.t2, 'Mudou de turma', remanejado=True)   # hoje na 1B
        Remanejamento.objects.create(tipo=self.tipos['Mudança de Turma'], aluno=matricula,
                                     turma_anterior=self.t1, turma_nova=self.t2, description='x')
        # segundo registro da mesma matrícula não conta duas vezes
        Remanejamento.objects.create(tipo=self.tipos['Mudança de Turma'], aluno=matricula,
                                     turma_anterior=self.t1, turma_nova=self.t2, description='x')
        turmas, totais = self.resumo()
        self.assertEqual(turmas['1A']['remanejados'], 1)
        self.assertEqual(turmas['1A']['saidas'], 0)
        self.assertEqual(turmas['1A']['ativos'], 3)            # não muda a conta da turma de origem
        self.assertEqual(turmas['1B']['remanejados'], 0)
        self.assertEqual(totais['total_remanejados'], 1)
        self.assertEqual(totais['total_saidas'], 0)

    def test_quem_voltou_para_a_turma_nao_conta_como_remanejado(self):
        matricula = self.nova(self.t1, 'Voltou')
        Remanejamento.objects.create(tipo=self.tipos['Mudança de Turma'], aluno=matricula,
                                     turma_anterior=self.t1, turma_nova=self.t2, description='x')
        turmas, _ = self.resumo()
        self.assertEqual(turmas['1A']['remanejados'], 0)

    def test_transferencia_nao_e_contada_como_remanejado(self):
        matricula = self.nova(self.t1, 'Transferido')
        Remanejamento.objects.create(tipo=self.tipos['Transferido'], aluno=matricula,
                                     turma_anterior=self.t1, description='x')
        turmas, _ = self.resumo()
        self.assertEqual((turmas['1A']['saidas'], turmas['1A']['remanejados']), (1, 0))

    def test_continua_uma_unica_consulta(self):
        with self.assertNumQueries(1):
            resumir_turmas(Turmas.objects.filter(escola=self.escola, ano_letivo=self.ano))

    def test_tela_mostra_coluna_saiu_e_remanejados(self):
        matricula = self.nova(self.t2, 'Mudou', remanejado=True)
        Remanejamento.objects.create(tipo=self.tipos['Mudança de Turma'], aluno=matricula,
                                     turma_anterior=self.t1, turma_nova=self.t2, description='x')
        usuario = User.objects.create_user(username='secretaria', password='x-teste-123')
        usuario.groups.add(Group.objects.get_or_create(name='Secretario')[0])
        with patch('core.signals.get_client_ip', return_value='127.0.0.1'):
            self.client.force_login(usuario)
        sessao = self.client.session
        sessao['escola_id'] = self.escola.id
        sessao['anoLetivo_id'] = self.ano.id
        sessao.save()
        r = self.client.get(reverse('Gestao_Escolar:GE_Escola_inicio'))
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, '<th title="Desistentes e transferidos.')
        self.assertContains(r, '+ 1 remanejado<')
