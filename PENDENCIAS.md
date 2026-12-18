# Pendências do Aprendix

Atualizado em 18/12/2026. Os itens abaixo ainda não foram implementados; todos exigem aprovação.

- [ ] Reduzir o peso da página `Escola/` (cerca de 4,9 MB de HTML).
- [ ] Corrigir arquivos estáticos com erro 404 (fontes do Font Awesome e `media_print.css`).
- [ ] Remover mensagens `print` de depuração.
- [ ] Ajustar `test_db_env.py`, que interrompe a suíte completa sem as variáveis do PostgreSQL.
- [ ] Revisar `seleciona_qrCode.html`: a função de impressão é chamada ao carregar a página e o endereço do SIEWEB está fixo no template.
- [ ] Barra de funções da tela inicial: "Cidade" e "Bairros" apontam para a mesma rota (`bairro-create`); "Série", "Grau/Nível Escolar" e "Tipo de Remanejamentos" têm `href="#"`. Resolver antes de migrar o menu (Etapa 07).
- [ ] Etapa 07 (tela inicial da escola): implementar o desenho aprovado em `inicio.html` e na base compartilhada, em commits pequenos, com o diff mostrado antes. Ver `docs/desenvolvimento/etapas/ETAPA-07.md`.
- [ ] Brasão da escola e impressão da tela inicial: o brasão exige campo novo em `Escola` e upload seguro de imagem; a impressão exige CSS de impressão. Detalhar e confirmar o escopo antes de implementar.

Há outros itens registrados na documentação privada do projeto.
