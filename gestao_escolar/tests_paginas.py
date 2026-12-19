from unittest.mock import patch

from django.contrib.auth.models import Group, User
from django.template.loader import render_to_string
from django.test import TestCase
from django.urls import reverse

from rh.models import Ano, Escola, Prefeitura


class PaginasSelecaoTests(TestCase):
    """Etapa 11, piloto: seleção de escola e de ano letivo são páginas, não janelas sobre Escola/inicio.html."""

    @classmethod
    def setUpTestData(cls):
        pref = Prefeitura.objects.create()
        cls.escola = Escola.objects.create(prefeitura=pref, nome_escola='Escola Piloto Oito')
        cls.ano = Ano.objects.create(prefeitura=pref, ano='2031')
        cls.usuario = User.objects.create_user(username='secretaria', password='x-teste-123', is_superuser=True)
        cls.usuario.groups.add(Group.objects.get_or_create(name='Secretario')[0])

    def entrar(self, com_escola=False):
        with patch('core.signals.get_client_ip', return_value='127.0.0.1'):
            self.client.force_login(self.usuario)
        if com_escola:
            sessao = self.client.session
            sessao['escola_id'] = self.escola.id
            sessao['anoLetivo_id'] = self.ano.id
            sessao.save()

    def test_escolas_e_pagina_propria_sem_painel_nem_janela(self):
        self.entrar()
        r = self.client.get(reverse('Gestao_Escolar:GE_inicio'))
        self.assertEqual(r.status_code, 200)
        self.assertTemplateUsed(r, 'Escola/paginas/seleciona_escola.html')
        self.assertTemplateUsed(r, 'Escola/pagina.html')
        self.assertTemplateNotUsed(r, 'Escola/inicio.html')
        self.assertContains(r, 'Escola Piloto Oito')
        self.assertContains(r, reverse('Gestao_Escolar:escola-selecionar', args=[self.escola.id]))
        self.assertNotContains(r, 'id="modalEscolaOverlay"')
        self.assertNotContains(r, 'navbar-custom')
        self.assertContains(r, '<h1')

    def test_ano_letivo_e_pagina_propria_e_mantem_a_selecao(self):
        self.entrar(com_escola=True)
        r = self.client.get(reverse('Gestao_Escolar:GE_anoLetivo'))
        self.assertEqual(r.status_code, 200)
        self.assertTemplateUsed(r, 'Escola/paginas/seleciona_anoLetivo.html')
        self.assertTemplateNotUsed(r, 'Escola/inicio.html')
        self.assertContains(r, '<option value="%d"' % self.ano.id)
        self.assertContains(r, 'selecionaAnoLetivo()')
        self.assertNotContains(r, 'id="modalEscolaOverlay"')
        # com escola escolhida, a página oferece o caminho de volta
        self.assertContains(r, reverse('Gestao_Escolar:GE_Escola_inicio'))

    def test_tela_inicial_sem_escola_continua_redirecionando_para_a_selecao(self):
        self.entrar()
        r = self.client.get(reverse('Gestao_Escolar:GE_Escola_inicio'))
        self.assertRedirects(r, reverse('Gestao_Escolar:GE_inicio'), fetch_redirect_response=False)

    def test_involucro_de_janela_antigo_continua_funcionando_para_o_portao_do_inicio(self):
        # Escola/inicio.html ainda o inclui quando outra view o renderiza sem escola na sessão
        html = render_to_string('Escola/partials/seleciona_escola.html', {'object_list': [self.escola]})
        self.assertIn('id="modalEscolaOverlay"', html)
        self.assertIn('Escola Piloto Oito', html)

    def test_visitante_vai_para_o_login_nas_duas_paginas(self):
        for nome in ('GE_inicio', 'GE_anoLetivo'):
            with self.subTest(nome):
                r = self.client.get(reverse('Gestao_Escolar:' + nome))
                self.assertEqual(r.status_code, 302)
                self.assertIn('login', r['Location'])
