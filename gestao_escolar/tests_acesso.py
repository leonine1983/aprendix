from django.contrib.auth.models import AnonymousUser, Group, User
from django.core.exceptions import PermissionDenied
from django.test import RequestFactory, TestCase
from django.urls import URLPattern, get_resolver, reverse

from .middleware import (
    AcessoGestaoEscolarMiddleware, PERFIS_POR_ROTA, ROTAS_AUTENTICADAS,
    ROTAS_PUBLICAS,
)
from .models import AlunoUser, Alunos
from .views.matriculaOnline.cadastroAlunoEtapa1_exibeSenha import (
    cadastro_aluno_etapa1_exibeSenha,
)


def rotas(padroes=None, namespace=""):
    for p in padroes or get_resolver().url_patterns:
        if isinstance(p, URLPattern):
            if namespace == "Gestao_Escolar":
                yield p
        else:
            yield from rotas(p.url_patterns, p.namespace or namespace)


def url_de(padrao):
    valores = {n: "1" for n in padrao.pattern.converters}
    return reverse(f"Gestao_Escolar:{padrao.name}", kwargs=valores)


class AcessoTests(TestCase):
    def usuario(self, grupo):
        u = User.objects.create_user(username=grupo, password="x-teste-123")
        u.groups.add(Group.objects.get_or_create(name=grupo)[0])
        return u

    def liberado(self, usuario, padrao):
        request = RequestFactory().get(url_de(padrao))
        request.user = usuario
        request.resolver_match = get_resolver().resolve(request.path_info)
        mw = AcessoGestaoEscolarMiddleware(lambda r: None)
        try:
            resposta = mw.process_view(request, request.resolver_match.func, (), {})
        except PermissionDenied:
            return False
        return resposta is None

    def test_nomes_da_matriz_existem(self):
        nomes = {p.name for p in rotas()}
        listados = set(PERFIS_POR_ROTA) | ROTAS_PUBLICAS | ROTAS_AUTENTICADAS
        self.assertEqual(listados - nomes, set())

    def test_visitante_so_acessa_rotas_publicas(self):
        for p in rotas():
            if p.name:
                with self.subTest(p.name):
                    self.assertEqual(self.liberado(AnonymousUser(), p), p.name in ROTAS_PUBLICAS)

    def test_visitante_redirecionado_ao_login_sem_executar_a_view(self):
        for nome, kwargs in [("GE_alunos_create_document", {"pk": 1}),
                             ("criaParecer", {"turma_id": 1}), ("excluir", {"pk": 1})]:
            with self.subTest(nome):
                r = self.client.post(reverse(f"Gestao_Escolar:{nome}", kwargs=kwargs))
                self.assertEqual(r.status_code, 302)
                self.assertIn("next=", r.url)

    def test_matriz_por_perfil(self):
        por_nome = {p.name: p for p in rotas() if p.name}
        casos = {
            "Aluno": ({"matricular_aluno"}, {"GE_Escola_alunos_delete", "gestao_turmas_update", "cria_ano"}),
            "Professor": ({"notas_usa_dialog"}, {"GE_Escola_alunos_delete", "edit_horario"}),
            "Coordenador": ({"notas_usa_dialog", "edit_horario"}, {"GE_Escola_alunos_delete"}),
            "Secretario": ({"GE_Escola_alunos_delete"}, {"cria_ano", "DadosEscola", "excluir"}),
            "Diretor": ({"DadosEscola"}, {"cria_ano", "excluir"}),
            "Admin": ({"cria_ano", "excluir", "DadosEscola"}, set()),
            "Merendeira": ({"calendario_mes_atual"}, {"GE_Escola_alunos_delete", "notas_usa_dialog"}),
        }
        for grupo, (sim, nao) in casos.items():
            usuario = self.usuario(grupo)
            for nome in sim | nao:
                with self.subTest(grupo=grupo, rota=nome):
                    self.assertEqual(self.liberado(usuario, por_nome[nome]), nome in sim)

    def aluno(self):
        Nacionalidade = Alunos._meta.get_field("nacionalidade").related_model
        Nacionalidade.objects.get_or_create(pk=Alunos._meta.get_field("nacionalidade").get_default() or 1)
        return Alunos.objects.create(
            nome_completo="ALUNO FICTICIO", nome_mae="MAE FICTICIA",
            CPF_mae="111.444.777-35")

    def ver_dados(self, usuario, aluno, sessao=None):
        # RequestFactory evita o signal de login, que exige o IP do cliente.
        request = RequestFactory().get("/")
        request.user, request.session = usuario, sessao or {}
        try:
            return cadastro_aluno_etapa1_exibeSenha(request, aluno_id=aluno.id).status_code
        except PermissionDenied:
            return 403

    def test_dados_de_acesso_exigem_titular_secretaria_ou_cadastro_recente(self):
        aluno = self.aluno()
        outro = self.usuario("Aluno")
        dono = User.objects.create_user(username="dono", password="x-teste-123")
        AlunoUser.objects.create(aluno=aluno, user=dono)
        self.assertEqual(self.ver_dados(AnonymousUser(), aluno), 403)
        self.assertEqual(self.ver_dados(outro, aluno), 403)
        self.assertEqual(self.ver_dados(dono, aluno), 200)
        self.assertEqual(self.ver_dados(self.usuario("Secretario"), aluno), 200)
        self.assertEqual(self.ver_dados(AnonymousUser(), aluno, {"cadastro_recente_id": aluno.id}), 200)

    def test_busca_publica_nao_lista_alunos(self):
        self.aluno()
        r = self.client.post(reverse("Gestao_Escolar:pesquisar_aluno"), {
            "nome_completo": "ALUNO", "nome_mae": "MAE", "CPF_mae": "111.444.777-35"})
        self.assertEqual(r.status_code, 200)
        self.assertContains(r, "Já existe um cadastro")
        self.assertNotContains(r, "ALUNO FICTICIO")
