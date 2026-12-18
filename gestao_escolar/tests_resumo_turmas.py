from unittest.mock import patch

from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse

from rh.models import Ano, Contrato, Encaminhamentos, Escola, Pessoas, Prefeitura, Profissao, Sexo

from .models import (
    Alunos, EscolaMatriculaOnline, Etnia, GrauEscolar, MatriculasOnline, Matriculas, Nacionalidade, Remanejamento,
    Serie_Escolar, SerieOnline, TamanhoRoupa, TiposRemanejamentos, Turmas,
)
from .views.resumo_turmas import resumir_turmas


class DadosDeTurmas(TestCase):
    """Escola com 3 turmas e 4 matrículas, usada pelos testes abaixo."""

    @classmethod
    def setUpTestData(cls):
        pref = Prefeitura.objects.create()
        cls.escola = Escola.objects.create(prefeitura=pref, nome_escola='Escola de teste')
        cls.ano = Ano.objects.create(prefeitura=pref, ano='2026')
        nac = Nacionalidade.objects.create(nome='Brasileira')
        cls.sexos = {n: Sexo.objects.create(nome=n) for n in ('Masculino', 'Feminino')}
        cls.etnias = {n: Etnia.objects.create(nome=n) for n in
                      ('Branca', 'Parda', 'Negra', 'Indigena', 'Não declarado')}
        cls.nac = nac
        cls.camisas = {n: TamanhoRoupa.objects.create(nome=n) for n in ('P', 'M')}
        serie = Serie_Escolar.objects.create(nome='1º Ano', nivel_escolar=GrauEscolar.objects.create(nome='Fundamental'))
        cls.t1 = Turmas.objects.create(nome='1A', escola=cls.escola, ano_letivo=cls.ano, serie=serie, quantidade_vagas=10)
        cls.t2 = Turmas.objects.create(nome='1B', escola=cls.escola, ano_letivo=cls.ano, serie=serie,
                                       quantidade_vagas=5, turma_concluida=True)
        Turmas.objects.create(nome='Vazia', escola=cls.escola, ano_letivo=cls.ano, serie=serie, quantidade_vagas=7)

        def aluno(sexo, etnia, autista=False):
            return Alunos.objects.create(nome_completo=f'Aluno {sexo}{etnia}{autista}', sexo=cls.sexos[sexo],
                                         etnia=cls.etnias[etnia], espectro_autista=autista, nacionalidade=nac)

        cls.matriculas = [
            (cls.t1, aluno('Masculino', 'Branca', True), 'P'),
            (cls.t1, aluno('Feminino', 'Parda'), 'M'),
            (cls.t1, aluno('Feminino', 'Negra'), 'P'),
            (cls.t2, aluno('Masculino', 'Parda'), 'M'),
        ]
        Matriculas.objects.bulk_create([
            Matriculas(aluno=a, turma=t, camisa_tamanho=cls.camisas[c]) for t, a, c in cls.matriculas
        ])


class ResumoTurmasTests(DadosDeTurmas):
    """Garante que a consulta única devolve os mesmos números da contagem por turma."""

    def test_numeros_iguais_a_contagem_por_turma(self):
        turmas = Turmas.objects.filter(escola=self.escola, ano_letivo=self.ano)
        info, totais, concluidas = resumir_turmas(turmas)
        for item, turma in zip(info, turmas):
            m = turma.related_matricula_turma
            self.assertEqual(item['nome'], turma.nome)
            self.assertEqual(item['matriculas'], m.count())
            self.assertEqual(item['autistas'], m.filter(aluno__espectro_autista=True).count())
            self.assertEqual(item['masculino'], m.filter(aluno__sexo__nome='Masculino').count())
            self.assertEqual(item['feminino'], m.filter(aluno__sexo__nome='Feminino').count())
            self.assertEqual(item['pardos'], m.filter(aluno__etnia__nome='Parda').count())
            self.assertEqual(item['P'], m.filter(camisa_tamanho__nome='P').count())
            self.assertEqual(item['M'], m.filter(camisa_tamanho__nome='M').count())
            self.assertEqual(item['concluida'], turma.turma_concluida)
        self.assertEqual([i['nome'] for i in info], ['1A', '1B', 'Vazia'])
        self.assertEqual(totais['total_turmas'], 3)
        self.assertEqual(totais['total_matriculas'], 4)
        self.assertEqual(totais['total_vagas'], 22)
        self.assertEqual(totais['vagas_disponiveis_total'], 18)
        self.assertEqual(totais['total_autistas'], 1)
        self.assertEqual(totais['total_masculino'], 2)
        self.assertEqual(totais['total_feminino'], 2)
        self.assertEqual(totais['total_pp'], 0)
        self.assertEqual((totais['total_ativos'], totais['total_saidas']), (4, 0))
        self.assertEqual((totais['total_p'], totais['total_m']), (2, 2))
        self.assertEqual(concluidas, 1)
        self.assertEqual([i['ocupacao'] for i in info], [30, 20, 0])
        self.assertEqual(totais['ocupacao_total'], 18)
        self.assertEqual(info[2]['vagas_disponiveis'], 7)

    def test_ativos_excluem_desistentes_e_transferidos_mas_nao_remanejados(self):
        def nova(turma, nome, **campos):
            aluno = Alunos.objects.create(nome_completo=nome, sexo=self.sexos['Feminino'],
                                          etnia=self.etnias['Indigena'], nacionalidade=self.nac)
            return Matriculas.objects.create(aluno=aluno, turma=turma, camisa_tamanho=self.camisas['P'], **campos)

        desistente_flag = nova(self.t2, 'Desistente por campo', desistente=True)
        transferido_reg = nova(self.t2, 'Transferido por registro')
        desistente_reg = nova(self.t2, 'Desistente por registro')
        remanejado = nova(self.t2, 'Mudou de turma', remanejado=True, situacao_na_turma='Remanejado do 1A')
        tipos = {n: TiposRemanejamentos.objects.create(nome=n, description='x')
                 for n in ('Desistente/Evasão Escolar', 'Transferido', 'Mudança de Turma')}
        Remanejamento.objects.create(tipo=tipos['Transferido'], aluno=transferido_reg, description='x')
        Remanejamento.objects.create(tipo=tipos['Desistente/Evasão Escolar'], aluno=desistente_reg, description='x')
        Remanejamento.objects.create(tipo=tipos['Mudança de Turma'], aluno=remanejado, description='x')
        # várias saídas registradas na mesma matrícula não podem contar duas vezes
        Remanejamento.objects.create(tipo=tipos['Transferido'], aluno=transferido_reg, description='x')
        _ = desistente_flag

        info, totais, _ = resumir_turmas(Turmas.objects.filter(escola=self.escola, ano_letivo=self.ano))
        t2 = next(i for i in info if i['nome'] == '1B')
        self.assertEqual((t2['matriculas'], t2['saidas'], t2['ativos']), (5, 3, 2))
        self.assertEqual(t2['ocupacao'], 40)
        self.assertEqual((totais['total_matriculas'], totais['total_saidas'], totais['total_ativos']), (8, 3, 5))
        # etnias: totais reais, inclusive indígenas
        self.assertEqual(t2['indigenas'], 4)
        self.assertEqual(totais['total_indigenas'], 4)
        self.assertEqual(totais['total_ndeclarados'], 0)

    def test_uma_unica_consulta(self):
        turmas = Turmas.objects.filter(escola=self.escola, ano_letivo=self.ano)
        with self.assertNumQueries(1):
            resumir_turmas(turmas)


class TelaInicialEscolaTests(DadosDeTurmas):
    def test_tela_inicial_mostra_indicadores_e_ocupacao(self):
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
        ind = r.context['indicadores']
        self.assertEqual(ind['alunos_matriculados'], 4)  # ativos
        self.assertEqual(ind['turmas'], 3)
        self.assertEqual(ind['profissionais'], 0)
        self.assertEqual(ind['pre_matriculas_a_revisar'], 0)
        self.assertContains(r, 'Alunos ativos')
        self.assertContains(r, 'ocupacao-barra')

    def abrir_inicio(self):
        usuario = User.objects.create_user(username='secretaria2', password='x-teste-123')
        usuario.groups.add(Group.objects.get_or_create(name='Secretario')[0])
        with patch('core.signals.get_client_ip', return_value='127.0.0.1'):
            self.client.force_login(usuario)
        sessao = self.client.session
        sessao['escola_id'] = self.escola.id
        sessao['anoLetivo_id'] = self.ano.id
        sessao.save()
        return self.client.get(reverse('Gestao_Escolar:GE_Escola_inicio'))

    def test_profissionais_contam_encaminhamentos_do_ano_sem_repetir_pessoa(self):
        outro_ano = Ano.objects.create(prefeitura=self.escola.prefeitura, ano='2027')
        outra_escola = Escola.objects.create(prefeitura=self.escola.prefeitura, nome_escola='Outra')
        funcao = Profissao.objects.create(nome_profissao='Professor', descricao='x')
        ana = Pessoas.objects.create(nome='Ana', sobrenome='Teste')
        beto = Pessoas.objects.create(nome='Beto', sobrenome='Teste')
        caio = Pessoas.objects.create(nome='Caio', sobrenome='Teste')

        coordenacao = Profissao.objects.create(nome_profissao='Coordenador', descricao='x')

        def encaminhar(pessoa, ano, escola, profissao=funcao):
            contrato, _ = Contrato.objects.get_or_create(
                ano_contrato=ano, contratado=pessoa, nome_escola=escola, defaults={'nome_profissao': profissao})
            return Encaminhamentos.objects.create(encaminhamento=contrato, destino=escola, profissao=profissao)

        encaminhar(ana, self.ano, self.escola)
        encaminhar(beto, self.ano, self.escola)
        encaminhar(beto, self.ano, self.escola, coordenacao)  # mesma pessoa, segunda função
        encaminhar(caio, outro_ano, self.escola)  # encaminhado só no ano seguinte
        encaminhar(ana, self.ano, outra_escola)   # outra escola

        r = self.abrir_inicio()
        self.assertEqual(r.context['indicadores']['profissionais'], 2)

    def test_pre_matriculas_a_revisar_ignora_confirmadas_e_impugnadas(self):
        online = EscolaMatriculaOnline.objects.create(escola=self.escola, ano_letivo=self.ano, ativo=True)
        serie = SerieOnline.objects.create(escola=online, serie=self.t1.serie, quantidade_vagas=10)

        def pre(confirma=False, impugnar=False):
            aluno = Alunos.objects.create(nome_completo='Pré', sexo=self.sexos['Feminino'], nacionalidade=self.nac)
            return MatriculasOnline.objects.create(aluno=aluno, serie=serie, confirma=confirma, impugnar=impugnar)

        pre()
        pre()
        pre(confirma=True)
        pre(impugnar=True)
        r = self.abrir_inicio()
        self.assertEqual(r.context['indicadores']['pre_matriculas_a_revisar'], 2)
