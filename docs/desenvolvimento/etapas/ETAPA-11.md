# ETAPA 11 — Telas como páginas: base e extends no lugar de janelas sobre `Escola/inicio.html`

## Objetivo e escopo
Hoje mais de 120 views renderizam `Escola/inicio.html` com `conteudo_page`, e o arquivo inclui cerca de 69 partials dentro de uma janela de 95% da tela (`modal_top.html` e `modal_bottom.html`). A etapa move cada tela para o padrão do Django: um template base, e cada tela estende dele e exibe o seu conteúdo. `Escola/inicio.html` fica só com o painel da tela inicial.

## Itens incluídos
Molde `Escola/pagina.html` (título, trilha "Início › Tela", botão de voltar, área de conteúdo); migração tela a tela, em lotes por módulo; um teste por tela migrada; remoção, no fim, de `modal_top`, `modal_bottom` e dos blocos `conteudo_page` de `inicio.html`.

## Itens excluídos
Mudança de rotas, nomes de URL ou permissões (a matriz de acesso fica como está); redesenho visual das telas; modal verdadeiro (Bootstrap) para confirmações curtas, que pode ser mantido e fica fora do escopo inicial.

## Pré-requisitos
Aprovação do usuário em 19/12/2026 (DT-007). Independente das Etapas 04 a 06. Pausa os itens restantes da Etapa 07 (4, 5, 6c e 6d), que compartilham o `inicio.html`.

## Subetapas
- 11.1 Molde `Escola/pagina.html` e piloto: "Nome das Escolas" e "Ano Letivo".
- 11.2 Lotes seguintes por módulo: Escola e Ano; Turmas; Alunos; Matrículas; RH (pessoas, contratos, decretos); Impressos e Boletins; Gestão de turmas e notas; Matrícula online.
- 11.3 Limpeza: remover os blocos `conteudo_page` de `inicio.html`, `modal_top`, `modal_bottom` e o `<style>` duplicado de `.modal-escola-overlay`.

## Entregáveis
Páginas com `{% extends %}`; testes por tela; `inicio.html` só com o painel.

## Arquivos e componentes envolvidos
`gestao_escolar/templates/Escola/**`, views dos apps `gestao_escolar`, `rh`, `admin_acessos` e `docsGestao_Escolar` que usam `conteudo_page`.

## Critérios de aceitação
- [ ] Cada tela migrada responde 200, usa seu template próprio e não traz o painel da tela inicial.
- [ ] Rotas, nomes de URL e permissões idênticos aos anteriores (`tests_acesso.py` verde).
- [ ] Formulários com erro reabrem na própria página, com a mensagem.
- [ ] Sem referência a `modalEscolaOverlay` nas telas migradas.

## Plano de testes
`manage.py test gestao_escolar rh` a cada lote, mais o teste da tela migrada; verificação visual em 360 px, tablet e desktop pelo usuário.

## Riscos e dependências
JavaScript preso a ids do invólucro antigo (`modalEscolaOverlay`, `fecharJanela`); views que reabrem `inicio.html` com erro de formulário; volume (cerca de 69 telas e 134 referências a `conteudo_page` em Python).

## Histórico de execução e checkpoint relacionado
- 19/12/2026: etapa aprovada pelo usuário e piloto preparado em diff (molde `Escola/pagina.html`; "Nome das Escolas" e "Ano Letivo" como páginas; `tests_paginas.py`). `manage.py test gestao_escolar rh`: 31 OK em SQLite; mutações nos testes do piloto foram detectadas. Não testado: navegador, PostgreSQL.
- Observações do piloto: `Pagina_inicio` já redireciona para a seleção de escola quando falta `escola_id`; `inicio.html` ainda tem um "portão" que inclui o seletor de escola para outras views sem escola, por isso o invólucro `partials/seleciona_escola.html` foi mantido (agora só envolve `seleciona_escola_conteudo.html`); `ListView_Escola` também atende `Turmas/all/` (`GE_Escola_turmas_lista`) e passa a mostrar a página de seleção de escola, como já mostrava; o partial `seleciona_anoLetivo.html` ficou sem uso e não foi apagado.

## Estado atual e próxima ação
- **Status:** EM PLANEJAMENTO (piloto em diff, aguardando commit e validação visual)
- **Próxima ação:** o usuário aplica o piloto, valida as duas páginas e aprova o lote seguinte (Escola e Ano).
