from django.db.models import Count, Exists, IntegerField, OuterRef, Q, Subquery
from django.db.models.functions import Coalesce

from gestao_escolar.models import Matriculas, Remanejamento

REL = 'related_matricula_turma'

# nome do dado -> filtro aplicado sobre as matrículas da turma
FILTROS = {
    'autistas': Q(**{f'{REL}__aluno__espectro_autista': True}),
    'masculino': Q(**{f'{REL}__aluno__sexo__nome': 'Masculino'}),
    'feminino': Q(**{f'{REL}__aluno__sexo__nome': 'Feminino'}),
    'brancos': Q(**{f'{REL}__aluno__etnia__nome': 'Branca'}),
    'pardos': Q(**{f'{REL}__aluno__etnia__nome': 'Parda'}),
    'negros': Q(**{f'{REL}__aluno__etnia__nome': 'Negra'}),
    'amarelos': Q(**{f'{REL}__aluno__etnia__nome': 'Amarela'}),
    'indigenas': Q(**{f'{REL}__aluno__etnia__nome': 'Indigena'}),
    'nDeclarados': Q(**{f'{REL}__aluno__etnia__nome': 'Não declarado'}),
    'PP': Q(**{f'{REL}__camisa_tamanho__nome': 'PP'}),
    'P': Q(**{f'{REL}__camisa_tamanho__nome': 'P'}),
    'M': Q(**{f'{REL}__camisa_tamanho__nome': 'M'}),
    'G': Q(**{f'{REL}__camisa_tamanho__nome': 'G'}),
    'GG': Q(**{f'{REL}__camisa_tamanho__nome': 'GG'}),
}

# Matrícula que saiu da escola. Hoje a saída fica registrada em `Remanejamento`
# (tipos "Desistente/Evasão Escolar" e "Transferido"); os campos `desistente` e
# `transferido` da matrícula também são considerados.
# "Mudança de Turma" NÃO é saída: a mesma matrícula passa para a nova turma
# (remanejado=True) e o aluno continua frequentando.
TIPO_SAIDA = Q(tipo__nome__istartswith='desist') | Q(tipo__nome__istartswith='transfer')

TOTAIS_ZERADOS = {
    'total_autistas': 0, 'total_masculino': 0, 'total_feminino': 0,
    'total_brancos': 0, 'total_pardos': 0, 'total_negros': 0,
    'total_amarelos': 0, 'total_indigenas': 0, 'total_ndeclarados': 0,
    'total_pp': 0, 'total_p': 0, 'total_m': 0, 'total_g': 0, 'total_gg': 0,
    'total_turmas': 0, 'total_vagas': 0, 'total_matriculas': 0,
    'total_saidas': 0, 'total_ativos': 0,
    'vagas_disponiveis_total': 0,
}


def percentual_ocupacao(matriculas, vagas):
    """Percentual de vagas ocupadas por alunos ativos (0 quando não há vagas definidas)."""
    return round(matriculas * 100 / vagas) if vagas else 0


def resumir_turmas(turmas):
    """Resumo das turmas com uma única consulta (sem uma consulta por dado/turma).

    Mantém as mesmas chaves e valores que a tela inicial da escola já usava.
    Retorna (lista de turmas, totais, quantidade de turmas concluídas).
    """
    anotacoes = {f'q_{nome}': Count(REL, filter=filtro) for nome, filtro in FILTROS.items()}
    saidas = (
        Matriculas.objects.filter(turma=OuterRef('pk'))
        .filter(
            Q(desistente=True) | Q(transferido=True)
            | Exists(Remanejamento.objects.filter(aluno=OuterRef('pk')).filter(TIPO_SAIDA))
        )
        .order_by().values('turma').annotate(n=Count('pk')).values('n')
    )
    turmas = turmas.annotate(
        q_matriculas=Count(REL),
        q_saidas=Coalesce(Subquery(saidas, output_field=IntegerField()), 0),
        **anotacoes,
    )

    turmas_info = []
    totais = TOTAIS_ZERADOS.copy()
    total_concluidas = 0

    for turma in turmas:
        dados = {nome: getattr(turma, f'q_{nome}') for nome in FILTROS}
        dados['concluida'] = turma.turma_concluida

        # Mesma regra de antes: só soma o que tem campo de total correspondente.
        for k, v in dados.items():
            key = f'total_{k.lower()}' if 'total_' + k.lower() in totais else k.lower()
            if key in totais:
                totais[key] += v

        totais['total_turmas'] += 1
        totais['total_vagas'] += turma.quantidade_vagas
        totais['total_matriculas'] += turma.q_matriculas
        ativos = turma.q_matriculas - turma.q_saidas
        totais['total_saidas'] += turma.q_saidas
        totais['total_ativos'] += ativos
        totais['vagas_disponiveis_total'] = totais['total_vagas'] - totais['total_matriculas']
        if turma.turma_concluida:
            total_concluidas += 1

        turmas_info.append({
            'nome': turma.nome,
            'descritivo_turma': turma.descritivo_turma,
            'matriculas': turma.q_matriculas,
            'saidas': turma.q_saidas,
            'ativos': ativos,
            'quantidade_vagas': turma.quantidade_vagas,
            'vagas_disponiveis': turma.vagas_disponiveis or turma.quantidade_vagas,
            'ocupacao': percentual_ocupacao(ativos, turma.quantidade_vagas),
            **dados,
        })

    totais['ocupacao_total'] = percentual_ocupacao(totais['total_ativos'], totais['total_vagas'])
    return turmas_info, totais, total_concluidas
