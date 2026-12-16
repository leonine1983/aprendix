"""
Controle de acesso por perfil das rotas do gestao_escolar.

Regra padrão: rota não listada aqui exige perfil de secretaria, direção ou
administração. Assim, uma rota nova nunca nasce pública.

Este controle NÃO isola dados por escola nem por dono do registro.
"""
from django.contrib.auth.views import redirect_to_login
from django.core.exceptions import PermissionDenied

from core.groups.gestao_escolar import (
    ADMINISTRACAO, COORDENACAO, DIRECAO, DOCENCIA, MATRICULA_ONLINE, SECRETARIA,
)

# Visitantes. A view de dados de acesso faz a própria verificação.
ROTAS_PUBLICAS = {
    "pesquisar_aluno",
    "cadastro_aluno_etapa1",
    "cadastro_aluno_etapa1_exibeSenha",
}

# Qualquer usuário autenticado (apoio a formulários, sem dados pessoais).
ROTAS_AUTENTICADAS = {
    "tutorial_pdf", "calendario_mes", "calendario_mes_atual",
    "ajax_get_cidades", "ajax_get_bairros",
    "ajax_carregar_cidades", "ajax_carregar_bairros",
}

_GRUPOS = (
    (ADMINISTRACAO, (
        "PrefeituraEditar", "excluir", "cria_ano", "editar_ano",
    )),
    (DIRECAO, (
        "CreateEscola", "DadosEscola", "UPdateEscolaDados",
    )),
    (MATRICULA_ONLINE, (
        "cadastro_aluno_etapa2", "cadastro_aluno_etapa3",
        "cadastro_aluno_etapa4", "cadastro_aluno_etapa5",
        "matricular_aluno", "matricular_alunoSerie",
    )),
    (COORDENACAO, (
        "GE_Escola_turmas", "GE_Escola_turmas_lista", "GE_Escola_Turmas_update",
        "validadeHorario", "validadeHorarioUpdate", "criar_horario",
        "edit_horario", "horario_update", "imprime_all_horarios",
        "apuracaoSelecTurma", "apuracaoSelec",
        "aprovaConselho", "aprovaConselhoCancela", "reprovaConselho",
    )),
    (DOCENCIA, (
        "GE_inicio", "GE_Escola_inicio", "escola-selecionar",
        "GE_anoLetivo", "selecionar-ano",
        "NotasAluno_all_create", "NotasAluno_one_create", "NotasAluno",
        "gestao_turmas_update", "criar_gestao_turma",
        "create_or_update_gestao_turmas", "recuperaFinal",
        "create_or_update_media_turmas", "notas_usa_dialog",
        "faltas_usa_dialog", "relatorio_plano_aula",
        "criaParecer", "criaParecerAluno", "criaParecerAlunoFinal", "resumo",
    )),
)

PERFIS_POR_ROTA = {rota: grupos for grupos, rotas in _GRUPOS for rota in rotas}


class AcessoGestaoEscolarMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        return self.get_response(request)

    def process_view(self, request, view_func, view_args, view_kwargs):
        view = getattr(view_func, "view_class", view_func)
        match = request.resolver_match
        if not (match.namespace == "Gestao_Escolar"
                or view.__module__.startswith("gestao_escolar.")):
            return None

        rota = match.url_name
        if rota in ROTAS_PUBLICAS:
            return None

        usuario = request.user
        if not usuario.is_authenticated:
            return redirect_to_login(request.get_full_path())

        if usuario.is_superuser or rota in ROTAS_AUTENTICADAS:
            return None

        perfis = PERFIS_POR_ROTA.get(rota, SECRETARIA)
        if usuario.groups.filter(name__in=perfis).exists():
            return None

        raise PermissionDenied("Acesso restrito ao perfil autorizado.")
