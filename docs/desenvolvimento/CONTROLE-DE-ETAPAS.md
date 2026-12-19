# Controle de Etapas

Estados permitidos: `NÃO INICIADA`, `EM PLANEJAMENTO`, `EM DESENVOLVIMENTO`, `EM TESTES`, `BLOQUEADA`, `CONCLUÍDA`.
Detalhes de cada etapa em `etapas/ETAPA-XX.md`. Atualizado em 18/12/2026.

| Etapa | Nome | Status | Subetapas | Dependências | Checkpoint/Commit |
|---|---|---|---|---|---|
| 01 | Base documental e baseline de testes | CONCLUÍDA | 01.1–01.4 ✔ | — | CP-002 / `d4ead8f` |
| 02 | Diagnóstico de segurança detalhado | EM TESTES | 02.1–02.4 executadas | 01 | CP-002 |
| 03 | Correções de configuração e segredos | EM TESTES | 03.1–03.2 ✔; 03.3 parcial | 02 + aprovação | `9ec0088` |
| 04 | Controle de acesso e isolamento de dados | NÃO INICIADA | 04.1–04.3 | 02 | — |
| 05 | Estáticos, depuração e higiene do repositório | NÃO INICIADA | 05.1–05.4 | 01 | — |
| 06 | Desempenho de páginas e consultas | NÃO INICIADA | 06.1–06.3 | 01, 04 | — |
| 07 | Templates responsivos e acessibilidade | EM DESENVOLVIMENTO | 07.1 ✔ diagnóstico; 07.2 em validação (lotes 1 e 2 enviados); 07.3–07.7 aprovadas (DT-008); tela inicial: itens 1 a 3 ✔ (de 6) | 05, 06 (dispensadas pelo usuário, ver DT-005) | Protótipo aprovado em 18/12/2026; plano de redesign aprovado em 19/12/2026 (DT-008); item 1 em `97f927a`; item 2 em `66456cf`; item 3 em `a9234f4`; 07.2 em `cf18cd0` e `bfaac09` |
| 08 | Cobertura de testes dos módulos | NÃO INICIADA | 08.1–08.3 | 04, 05 | — |
| 09 | Qualidade de código e dependências | NÃO INICIADA | 09.1–09.3 | 08 | — |
| 10 | Consolidação, deploy e relatório final | NÃO INICIADA | 10.1–10.3 | 01–09 | — |

## Etapa 01 — Base documental e baseline de testes
- **Objetivo:** criar a estrutura de continuidade e registrar o baseline real.
- **Entregáveis:** `docs/desenvolvimento/*`, `AGENTS.md`.
- **Critérios de aceitação:** ver `etapas/ETAPA-01.md`. Commit e push confirmados (`d4ead8f`).
- **Testes e resultados:** `check` sem erros (1 aviso do CKEditor 4); `makemigrations --check`: sem mudanças; 10 testes OK (SQLite). Ver `CHECKPOINT-ATUAL.md`.
- **Início:** 17/12/2026. **Conclusão:** 17/12/2026.
- **Próxima ação:** nenhuma.

## Etapa 02
Em revisão pelo usuário. Ver `etapas/ETAPA-02.md`.

## Etapa 03
Correções de configuração aplicadas e testadas em SQLite; falta validar a implantação. Ver `etapas/ETAPA-03.md`.

## Etapa 07
Em 19/12/2026 o usuário aprovou o redesign de UX/UI como escopo da etapa (DT-008): sete subetapas (07.1 a 07.7), janelas em tela quase cheia, começando só por `gestao_escolar`, em branch própria `etapa-07/redesign-ux` depois do PR da branch `etapa-07/item-3-e-6`. O diagnóstico (07.1) está em `etapas/ETAPA-07.md`. Antes disso: protótipo da tela inicial aprovado, item 1 em `97f927a`, item 2 em `66456cf`, item 3 em `a9234f4`, e 6a/6b em `15c3fce`, com validação visual em 360 px, tablet e desktop ainda pendente. Em 19/12/2026 a 07.2 recebeu dois lotes de CSS na branch `etapa-07/redesign-ux`: tokens, botões e formulários (`cf18cd0`) e tabelas e alertas (`bfaac09`), com validação visual pendente. Ver DT-005, DT-006, DT-008 e DT-009.

## Etapas 04 a 06 e 08 a 10
Todas `NÃO INICIADA`. Escopo, subetapas, critérios e riscos em `etapas/ETAPA-04.md` a `ETAPA-10.md` (exceto a 07). Nenhuma foi executada.

## Ordem e justificativa
Segurança (02–04) antes de desempenho e interface (06–07), conforme a prioridade do projeto. Etapa 05 reúne as pendências de `PENDENCIAS.md`.
