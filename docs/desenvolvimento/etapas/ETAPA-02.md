# ETAPA 02 — Diagnóstico de segurança detalhado

## Objetivo e escopo
Avaliar configuração de produção, autenticação, sessões, permissões, uploads, editor de texto rico e dependências, e classificar os achados por risco.

## Itens incluídos
Análise e relatório (somente leitura); execução de `bandit`, `pip-audit` e `check --deploy` em ambiente de teste.

## Itens excluídos
Correções (ficam na Etapa 03 e seguintes). Detalhes de falhas abertas NÃO são escritos neste repositório público.

## Pré-requisitos
Etapa 01

## Subetapas
- 02.1 Configuração de produção e segredos
- 02.2 Autenticação, sessões e CSRF
- 02.3 Uploads, mídia e editor de texto rico
- 02.4 Auditoria de dependências

## Entregáveis
Relatório entregue ao usuário no chat para registro na documentação privada; neste repositório, apenas status e referência genérica.

## Arquivos e componentes envolvidos
Somente leitura. Atualização dos documentos de continuidade.

## Critérios de aceitação
- [x] Cada subetapa analisada com evidência.
- [x] Achados classificados por risco e enviados ao usuário.
- [x] Repositório sem detalhes de vulnerabilidades abertas.

## Plano de testes
`bandit`, `pip-audit`, `check --deploy` (em ambiente de teste).

## Riscos e dependências
Registrar achados no local errado (repositório público).

## Histórico de execução e checkpoint relacionado
CP-002 (17/12/2026): análise executada; relatório entregue ao usuário.

## Estado atual e próxima ação
- **Status:** EM TESTES (aguardando revisão do usuário).
- **Próxima ação:** usuário registra o relatório na documentação privada e decide o escopo da correção.
