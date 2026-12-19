from rh.models import Decreto, Encaminhamentos


def contar_profissionais(escola, ano):
    """Pessoas diferentes ligadas à escola no ano letivo.

    Entram quem tem encaminhamento para a escola (pelo contrato do ano) e quem tem
    decreto ativo para a escola no ano. A mesma pessoa nos dois casos conta uma vez.
    """
    por_encaminhamento = Encaminhamentos.objects.filter(
        destino=escola, encaminhamento__ano_contrato_id=ano
    ).values_list('encaminhamento__contratado_id', flat=True)
    por_decreto = Decreto.objects.filter(
        destino=escola, Decreto_decretoAtivo__ano_ativo__id=ano
    ).values_list('profissional_id', flat=True)
    return len(set(por_encaminhamento) | set(por_decreto))
