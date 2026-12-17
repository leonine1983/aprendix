# ETAPA 04 — Controle de acesso e isolamento de dados

## Objetivo e escopo
Revisar permissões por perfil, o middleware de acesso e o isolamento de dados entre escolas e perfis (secretaria, professor, aluno, merenda, RH).

## Itens incluídos
Revisão de views, mixins, grupos e rotas; testes de permissão para cada perfil.

## Itens excluídos
Redesenho do modelo de perfis sem aprovação.

## Pré-requisitos
Etapa 02

## Subetapas
- 04.1 Mapear rotas e perfis
- 04.2 Revisar middleware e mixins
- 04.3 Testes de permissão por módulo

## Entregáveis
Matriz rota × perfil documentada e testes de permissão.

## Arquivos e componentes envolvidos
`gestao_escolar/middleware.py`, `core/permissions.py`, `core/groups/*`, views dos módulos.

## Critérios de aceitação
- [ ] Matriz rota × perfil documentada.
- [ ] Testes de acesso negado/permitido por perfil.
- [ ] Sem regressão nos testes existentes.

## Plano de testes
Testes de permissão e regressão.

## Riscos e dependências
Bloquear perfis legítimos por regra excessiva.

## Histórico de execução e checkpoint relacionado
Sem execução.

## Estado atual e próxima ação
- **Status:** NÃO INICIADA
- **Próxima ação:** Aguardar a conclusão das dependências e a aprovação do usuário para iniciar.
