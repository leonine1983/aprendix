from django.test import TestCase

from rh.models import (
    Ano, Contrato, Decreto, DecretoAnoLetivoAtivo, Encaminhamentos, Escola, Pessoas,
    Prefeitura, Profissao,
)

from .views.profissionais import contar_profissionais


class ProfissionaisTests(TestCase):
    def setUp(self):
        pref = Prefeitura.objects.create(nome="Prefeitura Teste")
        self.escola = Escola.objects.create(prefeitura=pref, nome_escola="Escola A")
        self.outra = Escola.objects.create(prefeitura=pref, nome_escola="Escola B")
        self.ano = Ano.objects.create(ano="2026")
        self.outro_ano = Ano.objects.create(ano="2027")
        self.funcao = Profissao.objects.create(nome_profissao="Professor", descricao="x")
        self.n = 0

    def pessoa(self):
        self.n += 1
        return Pessoas.objects.create(
            nome=f"P{self.n}", sobrenome="T", cpf=str(self.n), rg=str(self.n)
        )

    def encaminhar(self, pessoa, escola, ano, contrato_escola=None):
        contrato = Contrato.objects.create(
            ano_contrato=ano, contratado=pessoa, nome_escola=contrato_escola or escola
        )
        return Encaminhamentos.objects.create(
            encaminhamento=contrato, destino=escola, profissao=self.funcao
        )

    def decretar(self, pessoa, escola, ano_ativo=None):
        decreto = Decreto.objects.create(
            profissional=pessoa, destino=escola, profissao=self.funcao,
            ano_decreto=self.ano, numero_decreto="1",
        )
        if ano_ativo:
            DecretoAnoLetivoAtivo.objects.create(decreto=decreto, ano_ativo=ano_ativo)
        return decreto

    def test_sem_ninguem_conta_zero(self):
        self.assertEqual(contar_profissionais(self.escola, self.ano.id), 0)

    def test_conta_encaminhamento_e_decreto_ativo(self):
        self.encaminhar(self.pessoa(), self.escola, self.ano)
        self.decretar(self.pessoa(), self.escola, ano_ativo=self.ano)
        self.assertEqual(contar_profissionais(self.escola, self.ano.id), 2)

    def test_mesma_pessoa_nos_dois_caminhos_conta_uma_vez(self):
        p = self.pessoa()
        self.encaminhar(p, self.escola, self.ano)
        self.decretar(p, self.escola, ano_ativo=self.ano)
        self.assertEqual(contar_profissionais(self.escola, self.ano.id), 1)

    def test_pessoa_com_dois_encaminhamentos_conta_uma_vez(self):
        p = self.pessoa()
        self.encaminhar(p, self.escola, self.ano)
        self.encaminhar(p, self.escola, self.ano, contrato_escola=self.outra)
        self.assertEqual(contar_profissionais(self.escola, self.ano.id), 1)

    def test_ignora_outra_escola_e_outro_ano(self):
        self.encaminhar(self.pessoa(), self.outra, self.ano)
        self.encaminhar(self.pessoa(), self.escola, self.outro_ano)
        self.decretar(self.pessoa(), self.outra, ano_ativo=self.ano)
        self.decretar(self.pessoa(), self.escola, ano_ativo=self.outro_ano)
        self.assertEqual(contar_profissionais(self.escola, self.ano.id), 0)

    def test_decreto_sem_ativacao_no_ano_nao_conta(self):
        self.decretar(self.pessoa(), self.escola)
        self.assertEqual(contar_profissionais(self.escola, self.ano.id), 0)
