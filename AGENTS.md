# AGENTS.md — Aprendix

Instruções para agentes (Claude, Codex ou outros). O repositório é **público**: nunca escreva segredos, dados pessoais ou falhas de segurança abertas aqui ou em `docs/`. Esses itens vão na documentação privada do projeto.

## Antes de qualquer alteração
1. Leia `CLAUDE.md` e `PENDENCIAS.md` (obrigatório em todo chat).
2. Leia, em `docs/desenvolvimento/`: `PROMPT-MESTRE.md`, **`CHECKPOINT-ATUAL.md`**, `CONTROLE-DE-ETAPAS.md`, `HISTORICO-DE-CHECKPOINTS.md` e a `etapas/ETAPA-XX.md` atual.
3. Confira `git status`, branch e `git log`; verifique se o último commit documentado existe.
4. Compare checkpoint, controle e código real. Não confie só no resumo do chat.
5. Informe ao usuário: etapa/subetapa atual, status, concluído, em andamento, pendências e próxima ação.

## Regras
- **Analise antes de modificar e aguarde aprovação explícita** do usuário; implemente só o que foi autorizado. Diferencie correções solicitadas de melhorias sugeridas.
- Preserve funcionalidades, alterações do usuário e a identidade visual; sem operações destrutivas.
- Segurança em primeiro lugar; nunca enfraqueça proteções existentes.
- Execute os testes aplicáveis e registre resultados; informe o que não foi testado. Nunca declare sucesso sem evidência.
- Mantenha os documentos sincronizados com o código (controle, checkpoint, histórico, decisões, arquitetura, etapa).
- **Commit e push só com autorização, antes de cada um.** Nunca use force push. Nunca afirme push sem confirmação.
- Se o contexto da conversa estiver perto do limite, gere o checkpoint de continuidade e um prompt de retomada.

## Execução dos testes (sem PostgreSQL)
```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
SECRET_KEY=chave-apenas-para-testes DEBUG=True DB_SQLITE=True CSRF_TRUSTED_ORIGINS=http://localhost ALLOWED_HOSTS=localhost \
  .venv/bin/python manage.py test core gestao_escolar admin_acessos rh modulo_aluno \
  modulo_professor modulo_coordenacao modulo_atividadesPedagogicas merendaEscolar \
  docsGestao_Escolar arquitetura
```
