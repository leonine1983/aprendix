# Decisões Técnicas

## DT-001 — 17/12/2026 — Documentação sanitizada no repositório público
- **Contexto:** a skill pede registrar riscos e bugs nos documentos; o `CLAUDE.md` proíbe falhas abertas no repositório público.
- **Decisão:** os documentos versionados não contêm falhas de segurança abertas, segredos ou dados pessoais; referem "documentação privada". Detalhes de segurança são entregues ao usuário no chat para registro em `claude/pendencias-aprendix.md`.
- **Alternativas:** registrar tudo no repositório (rejeitada: risco de exposição); não documentar riscos (rejeitada: perde continuidade).
- **Justificativa:** respeita `CLAUDE.md` e preserva a continuidade. Aprovada pelo usuário.
- **Consequências:** o agente precisa do documento privado para ver o histórico de segurança completo; se indisponível, refazer o diagnóstico na Etapa 02.
- **Etapa:** 01.

## DT-002 — 17/12/2026 — Nenhuma alteração de segurança na Etapa 01
- **Contexto:** o usuário delegou ao agente decidir como tratar itens de segurança sem quebrar o sistema.
- **Decisão:** a Etapa 01 não altera código nem configuração. Correções de segurança ficam para as Etapas 02 (diagnóstico) e 03 (aplicação), com plano de migração e reversão por item e aprovação antes de aplicar.
- **Alternativas:** corrigir imediatamente (rejeitada: alguns itens, como rotação de chaves, podem invalidar sessões ou inscrições existentes e exigem coordenação de implantação).
- **Justificativa:** risco de interromper produção sem diagnóstico completo e sem janela de implantação.
- **Consequências:** itens críticos conhecidos permanecem abertos até a Etapa 03; recomenda-se tratá-los com prioridade.
- **Etapa:** 01, 02, 03.

## DT-003 — 17/12/2026 — Ordem das etapas: segurança antes de desempenho e interface
- **Decisão:** segurança e acesso (02–04) antes de desempenho (06) e templates (07). Etapa 05 agrupa as pendências já públicas de `PENDENCIAS.md`.
- **Justificativa:** prioridade máxima do projeto é segurança. **Etapa:** todas.

## DT-004 — 17/12/2026 — Baseline em SQLite via variáveis de ambiente
- **Contexto:** não há credenciais do PostgreSQL no ambiente de análise.
- **Decisão:** executar o baseline com `DB_SQLITE=True` passando variáveis na linha de comando, sem criar `.env` nem alterar `settings.py`.
- **Consequências:** testes específicos de PostgreSQL não são cobertos; registrado como teste não executado.
- **Etapa:** 01.

## DT-005 — 18/12/2026 — Etapa 07 antes das Etapas 05 e 06
- **Contexto:** o usuário quis ver como o design do sistema melhoraria e escolheu a Etapa 07.
- **Decisão:** iniciar a Etapa 07 pela tela inicial da escola, com protótipo antes de qualquer código. Etapas 04 a 06 continuam pendentes. Deploy só após aprovação dos layouts.
- **Alternativas:** seguir a ordem do plano (rejeitada pelo usuário).
- **Consequências:** a Etapa 06 (desempenho) fica depois; indicadores novos devem usar consultas agregadas para não piorar a página `Escola/`.
- **Etapa:** 07.

## DT-006 — 18/12/2026 — Design da tela inicial aprovado
- **Decisão:** adotar a barra de funções, os indicadores, o espaço do brasão e a impressão descritos em `etapas/ETAPA-07.md`, reutilizando os tokens do `template.html` da gestão escolar.
- **Justificativa:** protótipo aprovado pelo usuário em 18/12/2026. Implementação incremental, com diff mostrado antes de cada commit.
- **Etapa:** 07.

## DT-008 — 19/12/2026 — Redesign de UX/UI como novo escopo da Etapa 07; janelas em tela quase cheia
- **Contexto:** o usuário entregou uma missão de redesign completo de UX/UI (design system, estrutura global, modais, formulários, tabelas, responsividade e acessibilidade, WCAG 2.2 AA), exclusivamente visual. Em 19/12/2026 foi registrada e revertida uma proposta anterior de migrar as telas de janelas para páginas com `{% extends %}` (piloto desfeito nos commits `822f5a6` e `8d5e4a2`; a numeração DT-007 ficou só no histórico do Git).
- **Decisão:** (1) a missão passa a ser o escopo da Etapa 07, em sete subetapas (07.1 a 07.7); (2) as telas continuam como janelas sobre `Escola/inicio.html`, mas em tela quase cheia (`100vw` e `100dvh`, tela cheia no celular, cabeçalho e rodapé fixos, rolagem interna); formulários simples e confirmações curtas ficam compactos; processos extensos podem virar página completa só com aprovação caso a caso; (3) o trabalho segue em branch própria `etapa-07/redesign-ux`, a partir da `main` depois do PR da branch `etapa-07/item-3-e-6`; (4) começa só por `gestao_escolar`, e cada módulo seguinte exige novo OK; (5) evolui-se o "Verde Vivo" existente (tokens da base), sem criar identidade do zero.
- **Alternativas:** telas como páginas (rejeitada e revertida em 19/12/2026); manter o visual e só ajustar o CSS (insuficiente para a missão).
- **Consequências:** nada muda em models, migrations, views, URLs, APIs, permissões ou regras de validação; se uma melhoria visual exigir mudança de comportamento, a parte é interrompida e documentada antes. O item 5 antigo da Etapa 07 (brasão, com modelo e migration) fica fora do escopo visual e só segue com autorização própria.
- **Etapa:** 07.

## DT-009 — 19/12/2026 — 07.2: tokens em arquivo externo e CSS dos componentes limitado a `body.aprendix-ds`
- **Contexto:** os 53 tokens "Verde Vivo" vivem num `<style>` da base `gestao_escolar`; CSS global afetaria cerca de 350 templates e conviveria com `!important` e blocos `<style>` existentes.
- **Decisão:** (1) tokens novos em `base_static/global/css/aprendix-tokens.css`, só acrescentando nomes (sem redefinir os existentes); os tokens existentes migram para o arquivo na 07.3; (2) CSS dos componentes em `aprendix-components.css`, sempre sob `body.aprendix-ds`, ativado primeiro só na base do `gestao_escolar`; (3) entrega em lotes pequenos: lote 1 botões e formulários, lote 2 tabelas e alertas.
- **Alternativas:** tokens dentro do `<style>` da base; CSS global sem escopo; os cinco componentes num só commit.
- **Consequências:** o escopo permite desligar tudo removendo a classe do `<body>`; arquivos estáticos novos exigem `collectstatic` no deploy; o cabeçalho das tabelas muda em todas as telas da base (de branco para verde claro), exceto `table-dark` e `table-light`.
- **Etapa:** 07 (07.2).
