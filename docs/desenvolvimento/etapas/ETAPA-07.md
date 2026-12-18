# ETAPA 07 — Templates responsivos (mobile first) e acessibilidade

## Objetivo e escopo
Melhorar responsividade e acessibilidade de menus, formulários, tabelas, cards e modais, preservando a identidade visual.

## Itens incluídos
Ajustes incrementais em componentes compartilhados, retrato e paisagem em celular, tablet e computador.

## Itens excluídos
Reformulação visual abrangente sem aprovação.

## Pré-requisitos
Etapas 05 e 06 (previstas no plano). O usuário escolheu iniciar pela Etapa 07; ver DT-005.

## Subetapas
- 07.1 Inventário de componentes e problemas
- 07.2 Menus e navegação
- 07.3 Formulários e tabelas
- 07.4 Acessibilidade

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
3. Indicadores (consultas agregadas na view, sem N+1) e tabela de turmas.
4. CSS de impressão e botão "Imprimir".
5. Brasão (modelo, migration, upload seguro, template).
6. Revisão dos demais blocos de `inicio.html` (cards com cabeçalho `bg-info`, tabelas `table-bordered`, contraste) em itens separados.

## Prompt de retomada
"Projeto Aprendix (Django, repositório leonine1983/aprendix, branch main). Leia `CLAUDE.md`, `PENDENCIAS.md` e `docs/desenvolvimento/*`. Estamos na Etapa 07: o protótipo da tela inicial da escola foi aprovado (decisões acima). Os itens 1 (`97f927a`) e 2 (`66456cf`) da ordem sugerida já estão no código; a validação visual do item 2 (360 px, tablet e desktop) está pendente. Comece pelo item 3: analise a view e o template da tela inicial (`gestao_escolar/templates/Escola/inicio.html`) e a base `base_templates/gestao_escolar/template.html`, mostre o diff antes de qualquer alteração e aguarde minha autorização para commit e push. O deploy só ocorre depois da aprovação dos layouts. Não registre segredos ou falhas abertas no repositório público."

## Histórico de execução e checkpoint relacionado
- 18/12/2026: protótipo criado e aprovado.
- 18/12/2026: item 1 concluído em `97f927a` (4 linhas em `Escola/inicio.html`).
- 18/12/2026: item 2 testado em cópia local (`check` e 10 testes OK em SQLite) e commitado em `66456cf` (`Escola/inicio.html`, +49/−48). Testes não reexecutados sobre a `main` após o commit; verificação visual pendente.

## Estado atual e próxima ação
- **Status:** EM DESENVOLVIMENTO (itens 1 e 2 concluídos; item 2 aguardando validação visual)
- **Próxima ação:** validar visualmente o item 2; depois analisar o item 3 e mostrar o diff antes de qualquer commit.
