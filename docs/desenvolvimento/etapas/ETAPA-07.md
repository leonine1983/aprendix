# ETAPA 07 — Templates responsivos (mobile first) e acessibilidade

## Objetivo e escopo
Melhorar responsividade e acessibilidade de menus, formulários, tabelas, cards e modais, preservando a identidade visual.

## Itens incluídos
Ajustes incrementais em componentes compartilhados, retrato e paisagem em celular, tablet e computador.

## Itens excluídos
Mudanças em models, migrations, banco, views e regras de negócio, URLs, APIs, permissões, integrações e regras de validação. A reformulação visual abrangente foi aprovada em 19/12/2026 (DT-008), mas só como apresentação.

## Pré-requisitos
Etapas 05 e 06 (previstas no plano). O usuário escolheu iniciar pela Etapa 07; ver DT-005.

## Subetapas (redefinidas em 19/12/2026, DT-008)
- 07.1 Diagnóstico visual — ✔ feito em 19/12/2026 (resultado abaixo; aprovação do plano em 19/12/2026).
- 07.2 Design System: tokens completos (breakpoints 576/768/992/1200, z-index, anel de foco, escala tipográfica) e CSS compartilhado de componentes (botões, formulários, tabelas, badges, alertas), reestilizando as classes do Bootstrap pelos tokens.
- 07.3 Estrutura global: cabeçalho de página com breadcrumbs, rodapé, e as demais bases importando os mesmos tokens.
- 07.4 Componentes: janelas em tela quase cheia, confirmação acessível no lugar de `confirm()`, formulários (`as_p`), tabelas responsivas, alertas e toasts.
- 07.5 Templates em lotes com um commit por lote: `gestao_escolar` (inclui a tela inicial, itens 1 a 6 abaixo), depois `rh`, `admin_acessos`, professor e aluno, merenda, merendeiras e atividades pedagógicas, cada módulo só com novo OK.
- 07.6 Responsividade (320 a 1280 px) e acessibilidade (teclado, foco, ARIA).
- 07.7 Validação final.

## Entregáveis
Componentes revisados e lista de melhorias aprovadas.

## Arquivos e componentes envolvidos
`base_templates/**`, `base_static/**`, templates dos módulos.

## Critérios de aceitação
- [ ] Principais telas utilizáveis em 360 px de largura.
- [ ] Componentes compartilhados reutilizados.
- [ ] Identidade visual preservada.

## Plano de testes
Verificação visual em larguras de celular, tablet e desktop; testes de regressão.

## Riscos e dependências
Quebrar telas dependentes de CSS compartilhado.

## Diagnóstico visual (07.1, 19/12/2026)
Leitura do repositório (branch `etapa-07/item-3-e-6`, `6cab65d`); contagens aproximadas, porque o script pulou cerca de 8 arquivos com espaço no nome.
- **Arquitetura:** cerca de 350 templates em 9 módulos e 9 bases diferentes. Em `gestao_escolar`, 25 de 167 templates têm `<html>` próprio; em `admin_acessos`, 7 de 8.
- **Já existente:** o "Design System v2 Verde Vivo" (53 tokens) vive num `<style>` dentro de `base_templates/gestao_escolar/template.html`; os outros módulos não o recebem. Cabeçalho `app-header` e menu `app-sidebar` (gaveta no celular, rótulos ARIA) já existem.
- **CSS:** 270 blocos `<style>`, 711 `style=""` inline, 1.203 `!important`, cerca de 2.681 cores hexadecimais fixas. Breakpoints dispersos (768, 480, 640, 1024, 600, 576, 992, 800, 769, 767).
- **Bibliotecas:** CSS do Bootstrap 5.3.0-alpha3 com JS 5.1.3; jQuery em mais de uma cópia mais jQuery UI; três famílias de ícones (Font Awesome 775 usos, Bootstrap Icons 240, Material Symbols 16).
- **Janelas e modais:** 69 telas dentro de `inicio.html` (`conteudo_page`) com overlay próprio; botão "Sair" no rodapé de cada janela, ao lado de "Fechar janela"; 48 modais Bootstrap, 6 em tela cheia, nenhum com rolagem interna, 7 com `aria-modal`.
- **Formulários e tabelas:** 193 formulários, 22 com `{{ form.as_p }}`; 123 tabelas, 38 com `table-responsive`.
- **Acessibilidade:** 98 `href="#"`, 113 `onclick` inline, 16 `confirm()` e 18 `alert()`, 92 `outline` removidos contra 21 `:focus-visible`, 4 usos de `prefers-reduced-motion`, 11 imagens sem `alt`.
- **Outros:** a base traz dados estruturados com nota de avaliação e contas de rede social fictícias; `atividadesPedagogicas.html` tem cerca de 30 MB; `base_templates/Geral_RH/bootstrap/` guarda páginas de exemplo do Bootstrap aparentemente sem uso. Cada um desses itens só muda com aprovação própria.

## Decisões aprovadas em 18/12/2026
Protótipo "Aprendix: protótipo da tela inicial (Etapa 07)", feito como canvas de design no projeto do Claude (link privado, fora do repositório). Mostra "antes" (aproximação do código atual), "depois: computador" e "depois: celular". Dados do protótipo são fictícios.
1. A **barra de funções** substitui a barra azul interna (`navbar-custom`) de `Escola/inicio.html`, mantendo todos os itens e as mesmas rotas. No celular vira um botão "Funções".
2. Menu lateral e topo seguem a base `base_templates/gestao_escolar/template.html` (verde `#16A34A`/`#0F7C38`, Inter e Poppins). Botão primário com texto branco usa `#0F7C38` (contraste 5,3:1; `#16A34A` falha o AA com 3,3:1).
3. **Indicadores no topo** (alunos matriculados, turmas, profissionais, pré-matrículas a revisar) entram na tela inicial. Exigem consultas ao banco: é adição de código, deve ser mostrada em diff antes.
4. Atalhos rápidos: Novo aluno, Nova turma, Matricular. "Criar usuário" fica só na barra de funções.
5. Tabela "Turmas e alunos matriculados" com barra de ocupação e linha de total.
6. **Espaço para o brasão** ao lado do nome da escola. No sistema real depende de campo novo em `Escola` e upload seguro de imagem (validar tipo e tamanho).
7. **Impressão** da tela inicial: botão "Imprimir"; ao imprimir somem menu lateral, barra de funções, topo e atalhos; rodapé "Emitido em {data}".
8. Mobile First: menu lateral vira gaveta abaixo de 992 px; verificado em 390 px.
9. Implementar em **commits pequenos**, começando por `Escola/inicio.html` e pela base compartilhada, **mostrando o diff antes de cada commit**. Preservar rotas, permissões e funcionalidades existentes.
10. **Deploy só depois** de os layouts dos templates estarem aprovados.

## Ordem sugerida de implementação (cada item exige autorização)
1. ✔ Resolver os links com problema da barra de funções (concluído em `97f927a`, 18/12/2026; "Série", "Grau/Nível Escolar" e "Tipo de Remanejamentos" ficam desativados com o selo "em breve" até a criação das telas, registrada em `PENDENCIAS.md`).
2. ✔ CSS e estrutura da barra de funções em `inicio.html`, sem remover itens (commitado em `66456cf`, 18/12/2026; validação visual em 360 px, tablet e desktop ainda pendente).
3. ✔ Indicadores (consultas agregadas na view, sem N+1) e tabela de turmas (commitado em `a9234f4`, 18/12/2026; validação visual em 360 px, tablet e desktop pendente).
4. CSS de impressão e botão "Imprimir".
5. Brasão (modelo, migration, upload seguro, template). **Fora do escopo visual da DT-008:** altera modelo e migration, então só segue com autorização própria.
6. Revisão dos demais blocos de `inicio.html` (cards com cabeçalho `bg-info`, tabelas `table-bordered`, contraste) em itens separados.
   - 6a/6b ✔ (commit `15c3fce`, 19/12/2026): cabeçalhos dos dois cards com a classe `card-header-painel` (tokens da base, contraste 14,9:1) e botão "Risco de Evasão" em vermelho `#B42318` com texto branco (6,6:1; hover `#912018`), fonte `var(--font-ui)`. Só CSS e classes; rotas e lógica intactas.
   - 6c pendente: cores fixas das linhas da tabela de busca ativa (`.table-risco`, `#f5b3b3`/`#e0e0e0`/`#d0d0d0`) e `table-bordered`, para tokens.
   - 6d pendente: o `<style>` do fim do arquivo reabre `.modal-escola-overlay`, já definido mais acima, e sobrescreve parte (`max-height` 95vh contra 90vh, fonte do título e botões no celular). Não é duplicata pura; juntar muda um pouco o visual, então exige decisão.

## Prompt de retomada
"Projeto Aprendix (Django, repositório leonine1983/aprendix, branch main). Leia `CLAUDE.md`, `PENDENCIAS.md` e `docs/desenvolvimento/*`. Estamos na Etapa 07: o protótipo da tela inicial da escola foi aprovado (decisões acima). Os itens 1 (`97f927a`), 2 (`66456cf`) e 3 (`a9234f4`) estão na `main`. Também mesclados na `main` pelo PR #2 (`cda998c`): contagem de profissionais por encaminhamento e decreto (`bf48ac5`, `gestao_escolar/views/profissionais.py`), vagas e ocupação por alunos ativos com a coluna "Saíram" (`3463fcf`) e o item 6a/6b, contraste (`15c3fce`). A validação visual dos itens 2, 3 e 6 (360 px, tablet e desktop) está pendente. Na branch `etapa-07/redesign-ux` a 07.2 (Design System) já tem o lote 1 (`cf18cd0`, tokens, botões e formulários) e o lote 2 (`bfaac09`, tabelas e alertas), com validação visual pendente (seção "07.2 Design System: decisões e lotes" abaixo). Próximo passo: o usuário valida visualmente; depois PR da branch ou 07.3 (estrutura global). Os itens antigos 6c, 6d, 4 e 5 seguem como pendências; escolha com o usuário entre: 6c (tabelas da busca ativa para tokens), 6d (`<style>` final de `.modal-escola-overlay`), item 4 (impressão; depende de `css/media_print.css`, que retorna 404, ver `PENDENCIAS.md`) e item 5 (brasão, escopo a detalhar). A decisão 4 (atalhos rápidos) ainda não tem item numerado. Mostre o diff antes de qualquer alteração e aguarde minha autorização para commit e push. O deploy só ocorre depois da aprovação dos layouts. Não registre segredos ou falhas abertas no repositório público."

## Histórico de execução e checkpoint relacionado
- 19/12/2026: diagnóstico visual (07.1) apresentado e plano aprovado pelo usuário, com as cinco premissas da DT-008. Nenhuma alteração de código. Próximo passo: o usuário abre e mescla o PR da branch `etapa-07/item-3-e-6`; depois, branch `etapa-07/redesign-ux` a partir da `main` e início da 07.2.
- 18/12/2026: protótipo criado e aprovado.
- 18/12/2026: item 1 concluído em `97f927a` (4 linhas em `Escola/inicio.html`).
- 18/12/2026: item 2 testado em cópia local (`check` e 10 testes OK em SQLite) e commitado em `66456cf` (`Escola/inicio.html`, +49/−48). Verificação visual pendente.
- 18/12/2026: item 3 commitado em `a9234f4` (5 arquivos: `inicio.html`, `resumos.html`, `views.py`, `views/resumo_turmas.py` e `tests_resumo_turmas.py`). Reexecutado em clone novo sobre `a9234f4` (SQLite): `check` sem erros (1 aviso do CKEditor 4); `manage.py test gestao_escolar rh`, 12 OK; `manage.py test` completo, 16 OK e 1 erro de importação de `test_db_env.py` (variáveis do PostgreSQL ausentes, pendência conhecida). Verificação visual pendente.

## Decisões sobre o item 3 (18/12/2026)
- **Vagas e ocupação valem por alunos ativos.** Aluno ativo é a matrícula sem desistência, transferência ou saída registrada em `Remanejamento`; "Mudança de Turma" não é saída. Implementado em `3463fcf` (19/12/2026): "Vagas disponíveis" = limite de vagas menos alunos ativos, nunca negativo; a coluna "Saíram" mostra desistentes e transferidos, com os remanejados para outra turma em texto menor. O campo `Turmas.vagas_disponiveis` do modelo não é mais exibido e não foi alterado.
- **Profissionais:** contagem de pessoas distintas lotadas na escola no ano letivo, por encaminhamento ou decreto (`bf48ac5`).
- **Observação em aberto:** os indicadores de pré-matrículas consideram a escola e a matrícula online ativa, mas não o ano letivo; com duas matrículas online ativas na mesma escola, os números se somam.
- **Observação em aberto:** a decisão 4 (atalhos rápidos: Novo aluno, Nova turma, Matricular) ainda não aparece em nenhum item numerado e não existe no código.

- 19/12/2026: na branch `etapa-07/item-3-e-6`, testes `manage.py test gestao_escolar rh` com 26 OK (SQLite) em `bf48ac5`, `3463fcf` e `15c3fce`; mutações nos testes de profissionais e vagas foram detectadas. Não testado: PostgreSQL, produção e navegador.

## Estado atual e próxima ação
- **Status:** EM DESENVOLVIMENTO (07.1 feita; 07.2 com os lotes 1 e 2 enviados e validação visual pendente; itens 1 a 3 e 6a/6b da tela inicial concluídos).
- **Próxima ação:** validação visual dos lotes 1 e 2 da 07.2 pelo usuário; depois PR da branch `etapa-07/redesign-ux` ou 07.3 (estrutura global), com diff antes de cada commit e autorização para commit e push.

## 07.2 Design System: decisões e lotes (19/12/2026)
Decisões (DT-009), conforme implementado: (1) tokens novos em arquivo externo `base_static/global/css/aprendix-tokens.css`; (2) CSS dos componentes em `aprendix-components.css`, limitado a `body.aprendix-ds` e ativado só na base `gestao_escolar`; (3) primeiro lote só com botões e formulários.
- **Lote 1 (`cf18cd0`):** tokens (cores de apoio, anel de foco de 3 px, alvo de toque de 44 px, escala tipográfica, camadas de z-index), CSS de botões e formulários e os dois links de CSS na base, com a classe `aprendix-ds` no `<body>`. 3 arquivos, +167/−1.
- **Lote 2 (`bfaac09`):** tabelas (cabeçalho com `--color-bg-alt`, zebra, hover e borda por tokens, `table-dark` e `table-light` preservadas, espaçamento menor até 575 px) e alertas (fonte e raio por tokens, link sublinhado dentro do alerta, anel de foco no botão de fechar). 1 arquivo, +42/−2.
- **Fora dos lotes:** badges (nenhum caso de contraste a corrigir hoje); tabelas sem `table-responsive`, cerca de 74 de 104 arquivos (correção de HTML, entra na 07.4 por lote de templates, com aprovação); cores dos alertas (mantidas as do Bootstrap, que já passam no contraste).
- **Riscos:** o cabeçalho das tabelas muda em todas as telas da base; tabelas com cabeçalho colorido por classe própria (ex.: `bg-info`) podem ser afetadas; arquivos estáticos novos exigem `collectstatic` no deploy.
- **Pendente:** validação visual (360 px, tablet e desktop) de uma tela com tabela zebrada, uma com alerta, botões e formulários.
