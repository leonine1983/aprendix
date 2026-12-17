# Controle de Etapas

Estados permitidos: `NÃO INICIADA`, `EM PLANEJAMENTO`, `EM DESENVOLVIMENTO`, `EM TESTES`, `BLOQUEADA`, `CONCLUÍDA`.
Detalhes de cada etapa em `etapas/ETAPA-XX.md`. Atualizado em 17/12/2026.

| Etapa | Nome | Status | Subetapas | Dependências | Checkpoint/Commit |
|---|---|---|---|---|---|
| 01 | Base documental e baseline de testes | EM DESENVOLVIMENTO | 01.1 ✔, 01.2 ✔, 01.3 ✔, 01.4 pendente | — | CP-001 / sem commit ainda |
| 02 | Diagnóstico de segurança detalhado | NÃO INICIADA | 02.1–02.4 | 01 | — |
| 03 | Correções de configuração e segredos | NÃO INICIADA | 03.1–03.3 | 02 + aprovação | — |
| 04 | Controle de acesso e isolamento de dados | NÃO INICIADA | 04.1–04.3 | 02 | — |
| 05 | Estáticos, depuração e higiene do repositório | NÃO INICIADA | 05.1–05.4 | 01 | — |
| 06 | Desempenho de páginas e consultas | NÃO INICIADA | 06.1–06.3 | 01, 04 | — |
| 07 | Templates responsivos e acessibilidade | NÃO INICIADA | 07.1–07.4 | 05, 06 | — |
| 08 | Cobertura de testes dos módulos | NÃO INICIADA | 08.1–08.3 | 04, 05 | — |
| 09 | Qualidade de código e dependências | NÃO INICIADA | 09.1–09.3 | 08 | — |
| 10 | Consolidação, deploy e relatório final | NÃO INICIADA | 10.1–10.3 | 01–09 | — |

## Etapa 01 — Base documental e baseline de testes
- **Objetivo:** criar a estrutura de continuidade e registrar o baseline real.
- **Entregáveis:** `docs/desenvolvimento/*`, `AGENTS.md`.
- **Critérios de aceitação:** ver `etapas/ETAPA-01.md`. Pendente: commit e push autorizados e confirmados.
- **Testes e resultados:** `check` sem erros (1 aviso do CKEditor 4); `makemigrations --check`: sem mudanças; 10 testes OK (SQLite). Ver `CHECKPOINT-ATUAL.md`.
- **Início:** 17/12/2026. **Conclusão:** pendente.
- **Próxima ação:** aguardar autorização do usuário para commit e push.

## Etapas 02 a 10
Todas `NÃO INICIADA`. Escopo, subetapas, critérios e riscos em `etapas/ETAPA-02.md` a `ETAPA-10.md`. Nenhuma foi executada.

## Ordem e justificativa
Segurança (02–04) antes de desempenho e interface (06–07), conforme a prioridade do projeto. Etapa 05 reúne as pendências de `PENDENCIAS.md`.
