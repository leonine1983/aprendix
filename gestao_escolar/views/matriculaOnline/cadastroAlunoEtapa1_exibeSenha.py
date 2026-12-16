from django.core.exceptions import PermissionDenied
from django.shortcuts import render, redirect, get_object_or_404
from core.groups.gestao_escolar import SECRETARIA
from gestao_escolar.models import Alunos
from .matricualOnline_form import MatriculaOnline_etapa1
from django.contrib.auth.models import User, Group
from django.contrib import messages



def cadastro_aluno_etapa1_exibeSenha(request, aluno_id):
    usuario = request.user
    permitido = request.session.get('cadastro_recente_id') == aluno_id or (
        usuario.is_authenticated and (
            usuario.is_superuser
            or usuario.groups.filter(name__in=SECRETARIA).exists()
            or Alunos.objects.filter(id=aluno_id, alunoUser_related__user=usuario).exists()
        )
    )
    if not permitido:
        raise PermissionDenied("Acesso restrito ao titular do cadastro.")

    aluno = get_object_or_404(Alunos, id=aluno_id)       
    return render(request, 'Escola/matriculaOnline/etapa1_exibeSenha.html', {'aluno':aluno})

