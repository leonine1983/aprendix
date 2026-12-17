from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse

from core.models import ConfiguraPessoal


class AcessoSecretariaTests(TestCase):
    def setUp(self):
        self.grupo = Group.objects.create(name="Secretario")
        self.url = reverse("Gestao_Escolar:GE_inicio")

    def criar_usuario(self, username, secretario=True):
        usuario = User.objects.create_user(username, password="senha-de-teste-123")
        if secretario:
            usuario.groups.add(self.grupo)
        return usuario

    def entrar(self, usuario):
        # Usa a tela de login real: o registro de acesso exige o IP da requisição.
        return self.client.post(
            reverse("admin_acessos:login_create"),
            {
                "username": usuario.username,
                "password": "senha-de-teste-123",
                "perfil": "secretario",
            },
        )

    def test_secretario_acessa_sem_configuracao_previa(self):
        usuario = self.criar_usuario("secretaria")
        ConfiguraPessoal.objects.all().delete()
        self.entrar(usuario)

        resposta = self.client.get(self.url)

        self.assertEqual(resposta.status_code, 200)
        self.assertEqual(ConfiguraPessoal.objects.get().usuario, usuario)

    def test_cada_secretario_usa_a_propria_configuracao(self):
        primeiro = self.criar_usuario("primeiro")
        segundo = self.criar_usuario("segundo")
        ConfiguraPessoal.objects.all().delete()
        ConfiguraPessoal.objects.create(pk=1, usuario=primeiro, pagina_CardapiosEscolares=20)
        self.entrar(segundo)

        resposta = self.client.get(self.url)

        self.assertEqual(resposta.context["config"].usuario, segundo)

    def test_login_como_secretario_sem_grupo_recebe_403(self):
        visitante = self.criar_usuario("visitante", secretario=False)

        self.assertEqual(self.entrar(visitante).status_code, 403)

    def test_usuario_que_perdeu_o_grupo_recebe_403(self):
        usuario = self.criar_usuario("ex_secretario")
        self.entrar(usuario)
        usuario.groups.clear()

        self.assertEqual(self.client.get(self.url).status_code, 403)
