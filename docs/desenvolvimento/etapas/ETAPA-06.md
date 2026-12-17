# ETAPA 06 — Desempenho de páginas e consultas

## Objetivo e escopo
Reduzir o peso da página `Escola/` (cerca de 4,9 MB de HTML) e otimizar consultas ao banco.

## Itens incluídos
Medição, paginação ou carregamento sob demanda, `select_related`/`prefetch_related`.

## Itens excluídos
Mudança de arquitetura de dados.

## Pré-requisitos
Etapas 01 e 04

## Subetapas
- 06.1 Medir páginas e consultas
- 06.2 Otimizar a página `Escola/`
- 06.3 Otimizar consultas críticas

## Entregáveis
Medições antes e depois documentadas.

## Arquivos e componentes envolvidos
Views e templates de `gestao_escolar`; demais conforme medição.

## Critérios de aceitação
- [ ] Redução mensurável do tamanho da página `Escola/`.
- [ ] Quantidade de consultas reduzida nos pontos críticos.
- [ ] Sem regressão funcional.

## Plano de testes
Testes de regressão e medição de consultas.

## Riscos e dependências
Alterar comportamento de listagens existentes.

## Histórico de execução e checkpoint relacionado
Sem execução.

## Estado atual e próxima ação
- **Status:** NÃO INICIADA
- **Próxima ação:** Aguardar a conclusão das dependências e a aprovação do usuário para iniciar.
