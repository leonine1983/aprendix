# Histórico de Checkpoints (append-only)

Não apagar entradas antigas. Cada novo checkpoint é acrescentado ao final.

## CP-001 — 17/12/2026
- **Etapa/subetapa:** Etapa 01 (01.1, 01.2, 01.3 concluídas; 01.4 pendente).
- **Estado antes:** projeto sem documentação de continuidade; `main` em `edc323e`, árvore limpa.
- **Estado depois:** estrutura `docs/desenvolvimento/` e `AGENTS.md` criados localmente (não commitados); baseline de testes registrado.
- **Resumo das alterações:** criação de documentos; nenhum código, configuração ou dependência alterado.
- **Testes e resultados:** ver `CHECKPOINT-ATUAL.md` (itens 12 e 13).
- **Commit/branch:** branch `main`; nenhum commit novo.
- **Sincronização remota:** NÃO REALIZADA. Aguarda autorização do usuário.
- **Próxima ação:** com autorização, commit e push da documentação; depois iniciar a Etapa 02.

## CP-002 — 17/12/2026
- **Etapa/subetapa:** Etapa 01 concluída; Etapa 02 (02.1–02.4) executada, em revisão.
- **Estado antes:** `main` em `d4ead8f`. **Depois:** somente documentos de continuidade alterados.
- **Testes e resultados:** 10 testes OK (SQLite). Auditorias executadas; resultados na documentação privada.
- **Commit/branch:** `main`; este registro ainda sem commit.
- **Sincronização remota:** pendente.
- **Próxima ação:** revisão do relatório e aprovação do escopo de correção.

## CP-003 — 19/12/2026
- **Etapa/subetapa:** Etapa 07; 07.1 (diagnóstico) feita; itens 1 a 3 e 6a/6b da tela inicial concluídos; 07.2 em análise.
- **Estado antes:** `main` em `7e09d75`, com 5 commits da branch `etapa-07/item-3-e-6` ainda sem PR; documentos desatualizados em relação ao código.
- **Estado depois:** PR #2 mesclado (`cda998c`); branch `etapa-07/redesign-ux` com a DT-008 (`d547aec`); checkpoint e histórico sincronizados.
- **Resumo das alterações:** apenas documentação neste registro. Código da etapa: `97f927a`, `66456cf`, `a9234f4`, `bf48ac5`, `3463fcf`, `15c3fce`, `35ffddf`, `6cab65d`.
- **Testes e resultados:** `manage.py test gestao_escolar rh`, 26 OK (SQLite) sobre `bf48ac5`, `3463fcf` e `15c3fce`; suíte completa com 1 erro conhecido em `test_db_env.py` (variáveis do PostgreSQL). Não testado: PostgreSQL, produção e navegador.
- **Commit/branch:** branch `etapa-07/redesign-ux`; este registro ainda sem commit no momento da escrita.
- **Sincronização remota:** pendente (o usuário aplica o patch, commita e dá push).
- **Próxima ação:** decisões da 07.2 e início do CSS compartilhado.

---
