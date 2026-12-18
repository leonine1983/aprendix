# CHECKPOINT ATUAL

> Último checkpoint histórico: **CP-002** (a Etapa 03 está registrada aqui, ainda sem checkpoint próprio). Este arquivo permite retomar o trabalho sem depender do chat.
> Repositório público: nenhum segredo, dado pessoal ou falha aberta é registrado aqui.

1. **Projeto:** Aprendix, sistema web de gestão escolar em Django. Evolução técnica com foco em segurança, qualidade e responsividade, com aprovação do usuário antes de cada alteração.
2. **Atualizado em:** 18/12/2026. **Branch:** `main`.
3. **Etapa atual:** 07 — Templates responsivos (protótipo da tela inicial aprovado; item 1 da ordem de implementação concluído; `EM DESENVOLVIMENTO`). A Etapa 03 segue `EM TESTES` (falta validar a implantação) e a Etapa 02 em revisão do usuário.
4. **Último checkpoint:** CP-002. **Último commit de código confirmado:** `97f927a` (`fix(inicio): corrige links da barra de funcoes`, Etapa 07, item 1). Anteriores: `d732f2a` (link do QR code) e `9ec0088` (Etapa 03). **Último commit do remoto antes desta atualização:** `64b79f1`.
5. **Diretório de trabalho:** documentos do CP-002 já commitados e enviados (`2bd870a`). Esta correção do checkpoint é um commit documental posterior. O estado de uma cópia local não foi verificado.
6. **Concluído:** Etapa 01; análise das subetapas 02.1 a 02.4; registro do CP-002; correções de configuração da Etapa 03 (`9ec0088`); link do QR code (`d732f2a`); protótipo da tela inicial aprovado (DT-005 e DT-006); **Etapa 07, item 1:** links da barra de funções corrigidos (`97f927a`): "Série", "Grau/Nível Escolar" e "Tipo de Remanejamentos" aparecem desativados com o selo "em breve" e "Cidade" e "Bairros" usam rotas distintas. A criação dessas telas está em `PENDENCIAS.md` (`64b79f1`).
7. **Em andamento:** Etapa 07, item 2 (CSS e estrutura da barra de funções em `Escola/inicio.html`): diff preparado e testado em cópia local, aguardando autorização para commit e push. Validação da Etapa 03 em produção.
8. **Falta fazer:** (a) Etapa 07, itens 2 a 6 conforme `etapas/ETAPA-07.md`; (b) validar a implantação da Etapa 03 e documentar implantação e reversão; (c) aprovar o escopo da Etapa 05 e, depois, da Etapa 04.
9. **Arquivos modificados nesta atualização:** `docs/desenvolvimento/CHECKPOINT-ATUAL.md`, `CONTROLE-DE-ETAPAS.md` e `etapas/ETAPA-07.md`.
10. **Testes executados:** `check` sem erros (1 aviso do CKEditor 4) e suíte dos apps, 10 testes OK (SQLite), antes de `9ec0088` e novamente em 18/12/2026 sobre `64b79f1` com o diff do item 2 aplicado só em cópia local (o template `Escola/inicio.html` compila). Nada foi executado sobre a documentação.
11. **Testes não executados:** PostgreSQL, produção, navegador (verificação visual em 360 px, tablet e desktop).
12. **Próxima ação exata:** o usuário aprova (ou ajusta) o diff do item 2; depois commit e push com autorização. Prompt de retomada na própria ETAPA-07.