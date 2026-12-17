# CHECKPOINT ATUAL

> Último checkpoint histórico: **CP-001**. Este arquivo permite retomar o trabalho sem depender do chat.
> Repositório público: nenhum segredo, dado pessoal ou falha aberta é registrado aqui.

1. **Projeto:** Aprendix, sistema web de gestão escolar em Django. Evolução técnica com foco em segurança, qualidade e responsividade, com aprovação do usuário antes de cada alteração.
2. **Atualizado em:** 17/12/2026. **Branch:** `main`.
3. **Etapa atual:** 01 — Base documental e baseline de testes. **Subetapa:** 01.4 (sincronização Git). **Status:** `EM DESENVOLVIMENTO`.
4. **Último checkpoint:** CP-001. **Último commit confirmado:** `edc323e` ("docs: registra pendências e regras do projeto"), anterior a este trabalho.
5. **Diretório de trabalho:** alterações pendentes (arquivos novos, não commitados): `AGENTS.md` e `docs/desenvolvimento/**`.
6. **Concluído:** 01.1 estrutura documental; 01.2 baseline de testes; 01.3 `AGENTS.md`.
7. **Em andamento:** 01.4 — aguardando autorização do usuário para commit e push.
8. **Falta fazer (em ordem):** (a) commit e push da documentação, com autorização; (b) marcar a Etapa 01 `CONCLUÍDA` após push confirmado; (c) iniciar a Etapa 02 mediante aprovação.
9. **Arquivos criados:** `AGENTS.md`; `docs/desenvolvimento/{PROMPT-MESTRE,CONTROLE-DE-ETAPAS,CHECKPOINT-ATUAL,HISTORICO-DE-CHECKPOINTS,DECISOES-TECNICAS,ARQUITETURA}.md`; `docs/desenvolvimento/etapas/ETAPA-01.md` a `ETAPA-10.md`. Modificados: nenhum. Removidos: nenhum.
10. **Decisões técnicas:** DT-001 a DT-004 em `DECISOES-TECNICAS.md`.
11. **Migrations/infraestrutura:** nenhuma alteração.
12. **Testes executados (ambiente: Python 3.12.3, venv com `requirements.txt`, SQLite via variáveis de ambiente `DB_SQLITE=True`, `DEBUG=True`, `CSRF_TRUSTED_ORIGINS`, `ALLOWED_HOSTS`):**
    - `python manage.py check` → sem erros; 1 aviso `ckeditor.W001` (django-ckeditor 4 sem suporte).
    - `python manage.py makemigrations --check --dry-run` → "No changes detected".
    - `python manage.py test core gestao_escolar admin_acessos rh modulo_aluno modulo_professor modulo_coordenacao modulo_atividadesPedagogicas merendaEscolar docsGestao_Escolar arquitetura` → 10 testes, OK.
13. **Testes não executados:** suíte contra PostgreSQL (sem credenciais); `python manage.py test` sem argumentos (`test_db_env.py` é pendência conhecida, não reproduzida); `check --deploy`; `bandit`; `pip-audit`; testes manuais em navegador.
14. **Riscos e limitações conhecidos (nível público):** cobertura de testes baixa (apenas `core` e `gestao_escolar` têm testes reais); aviso do CKEditor 4; pendências de `PENDENCIAS.md`. Itens de segurança estão na documentação privada do projeto e serão tratados nas Etapas 02 e 03.
15. **Dependências adicionadas/alteradas:** nenhuma.
16. **Configurações necessárias:** variáveis de ambiente `DEBUG`, `CSRF_TRUSTED_ORIGINS`, `ALLOWED_HOSTS`, `DB_SQLITE` ou `DB_NAME/DB_USER/DB_PASSWORD/DB_HOST/DB_PORT`. Valores nunca são registrados.
17. **Próxima ação exata:** perguntar ao usuário se autoriza `git add AGENTS.md docs/` + commit `docs(continuidade): cria base documental e registra baseline` + `git push origin main`. Após confirmação do push, atualizar este arquivo, `CONTROLE-DE-ETAPAS.md`, `ETAPA-01.md` e acrescentar CP-002.
18. **Critérios antes de avançar:** push confirmado; usuário aprovar o início da Etapa 02.
19. **Push/PR:** push NÃO realizado. Nenhum PR.

## Protocolo de retomada (resumo)
Ler `CLAUDE.md`, `PENDENCIAS.md`, `AGENTS.md`, `PROMPT-MESTRE.md`, este arquivo, `CONTROLE-DE-ETAPAS.md`, `HISTORICO-DE-CHECKPOINTS.md` e a `ETAPA-XX.md` atual; conferir `git status` e `git log`; só então agir.
