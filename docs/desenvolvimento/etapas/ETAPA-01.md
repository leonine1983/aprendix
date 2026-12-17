# ETAPA 01 — Base documental e baseline de testes

## Objetivo e escopo
Criar a estrutura de continuidade em `docs/desenvolvimento/` e o `AGENTS.md`, e registrar o estado real de testes e verificações antes de qualquer correção.

## Itens incluídos
Documentos de continuidade; `AGENTS.md`; execução e registro do baseline (check, migrations, testes).

## Itens excluídos
Qualquer alteração de código, configuração, templates ou dependências.

## Pré-requisitos
Nenhuma

## Subetapas
- 01.1 Criar estrutura documental
- 01.2 Executar e registrar baseline de testes
- 01.3 Criar `AGENTS.md`
- 01.4 Sincronização Git (depende de autorização do usuário para commit e push)

## Entregáveis
`docs/desenvolvimento/*`, `AGENTS.md`, baseline registrado no checkpoint.

## Arquivos e componentes envolvidos
`docs/desenvolvimento/**`, `AGENTS.md`.

## Critérios de aceitação
- [ ] Todos os documentos do protocolo existem e refletem o estado real.
- [ ] Baseline de `check`, `makemigrations --check` e testes registrado com comandos e resultados.
- [ ] Nenhuma falha de segurança aberta, segredo ou dado pessoal nos documentos.
- [ ] Commit e push realizados com autorização e confirmados.

## Plano de testes
Executar `manage.py check`, `makemigrations --check --dry-run` e a suíte dos apps do projeto.

## Riscos e dependências
Documentação divergir do código; vazar detalhes sensíveis em repositório público.

## Histórico de execução e checkpoint relacionado
CP-001 (17/12/2026): estrutura criada e baseline executado.

## Estado atual e próxima ação
- **Status:** EM DESENVOLVIMENTO
- **Próxima ação:** Aguardar autorização do usuário para commit e push da documentação (subetapa 01.4); após o push confirmado, marcar a etapa como CONCLUÍDA.
