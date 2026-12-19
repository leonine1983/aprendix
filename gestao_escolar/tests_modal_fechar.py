from unittest.mock import patch

from django.contrib.auth.models import Group, User
from django.test import TestCase
from django.urls import reverse

from rh.models import Ano, Escola, Prefeitura


class SairDaJanelaVoltaParaOInicioTests(TestCase):
    """Toda janela (modal_top) informa a tela inicial como destino ao ser fechada."""

    @classmethod
    def setUpTestData(cls):
        pref = Prefeitura.objects.create()
        cls.escola = Escola.objects.create(prefeitura=pref, nome_escola='Escola da Janela')
        cls.ano = Ano.objects.create(prefeitura=pref, ano='2032')
        cls.usuario = User.objects.create_user(username='secretaria', password='x-teste-123', is_superuser=True)
        cls.usuario.groups.add(Group.objects.get_or_create(name='Secretario')[0])

    def entrar(self):
        with patch('core.signals.get_client_ip', return_value='127.0.0.1'):
            self.client.force_login(self.usuario)
        sessao = self.client.session
        sessao['escola_id'] = self.escola.id
        sessao['anoLetivo_id'] = self.ano.id
        sessao.save()

    def test_janelas_trazem_o_destino_inicio(self):
        self.entrar()
        destino = reverse('Gestao_Escolar:GE_Escola_inicio')
        for nome in ('GE_anoLetivo', 'GE_inicio'):
            with self.subTest(nome):
                r = self.client.get(reverse('Gestao_Escolar:' + nome))
                self.assertEqual(r.status_code, 200)
                self.assertContains(r, 'id="modalEscolaOverlay" data-url-inicio="%s"' % destino)

    def test_so_um_manipulador_de_fechamento(self):
        self.entrar()
        r = self.client.get(reverse('Gestao_Escolar:GE_anoLetivo'))
        html = r.content.decode()
        self.assertEqual(html.count("getElementById('modalEscolaOverlay')"), 1)
        self.assertIn("window.location.assign(destino)", html)
        self.assertNotIn("overlay.style.display = 'none'", html)
