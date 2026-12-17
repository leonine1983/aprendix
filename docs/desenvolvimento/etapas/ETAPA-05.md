# ETAPA 05 — Estáticos, depuração e higiene do repositório

## Objetivo e escopo
Resolver as pendências de `PENDENCIAS.md`: erros 404 de estáticos, mensagens `print` de depuração, `test_db_env.py` e `.gitignore`.

## Itens incluídos
Fontes do Font Awesome e `media_print.css` com 404; remoção de `print` de depuração; ajuste de `test_db_env.py`; inclusão de `db.sqlite3.bak` no `.gitignore`.

## Itens excluídos
Redesign visual.

## Pré-requisitos
Etapa 01

## Subetapas
- 05.1 Corrigir estáticos com 404
- 05.2 Remover `print` de depuração
- 05.3 Ajustar `test_db_env.py`
- 05.4 Atualizar `.gitignore`

## Entregáveis
Pendências correspondentes marcadas como concluídas em `PENDENCIAS.md`.

## Arquivos e componentes envolvidos
`base_static/**`, templates que referenciam os estáticos, views com `print`, `test_db_env.py`, `.gitignore`.

## Critérios de aceitação
- [ ] Nenhum 404 de estático nas páginas principais.
- [ ] Suíte completa roda sem depender de variáveis do PostgreSQL.
- [ ] `PENDENCIAS.md` atualizado com data.

## Plano de testes
Suíte completa, `collectstatic`, navegação nas páginas afetadas.

## Riscos e dependências
Remover `print` que algum fluxo use como saída esperada.

## Histórico de execução e checkpoint relacionado
Sem execução.

## Estado atual e próxima ação
- **Status:** NÃO INICIADA
- **Próxima ação:** Aguardar a conclusão das dependências e a aprovação do usuário para iniciar.
