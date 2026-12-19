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

## DT-007 — 19/12/2026 — Telas como páginas, não como janelas sobre `inicio.html`
- **Contexto:** `Escola/inicio.html` serve de painel e de roteador de cerca de 69 telas, mostradas numa janela de 95% da tela (`modal_top`/`modal_bottom`). Isso dificulta voltar, compartilhar URL, acessibilidade, uso no celular e a manutenção do arquivo.
- **Decisão:** adotar o padrão do Django (template base e `{% extends %}` por tela), migrando em lotes pequenos, começando por um piloto ("Nome das Escolas" e "Ano Letivo"). Páginas para listas, formulários e impressos; modal verdadeiro só para confirmações curtas, se necessário.
- **Alternativas:** manter as janelas e só limpar o CSS (rejeitada pelo usuário como direção).
- **Consequências:** rotas, nomes de URL e permissões não mudam; os itens 4, 5, 6c e 6d da Etapa 07 ficam em pausa; nova Etapa 11 (a 08 já era a cobertura de testes).
- **Etapa:** 11.
