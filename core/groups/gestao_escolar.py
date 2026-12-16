"""Matriz de acesso das rotas do módulo gestao_escolar."""

ADMINISTRACAO = ("Admin",)
DIRECAO = ADMINISTRACAO + ("Diretor",)
SECRETARIA = DIRECAO + ("Secretario",)
COORDENACAO = SECRETARIA + ("Coordenador",)
DOCENCIA = COORDENACAO + ("Professor",)
MATRICULA_ONLINE = SECRETARIA + ("Aluno",)
