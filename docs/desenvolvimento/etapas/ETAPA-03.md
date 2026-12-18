# ETAPA 03 — Correções de configuração e segredos

## Objetivo e escopo
Aplicar, de forma incremental e sem interromper o sistema em produção, as correções aprovadas na Etapa 02.

## Itens incluídos
Somente itens aprovados pelo usuário, com plano de migração e reversão para cada um.

## Itens excluídos
Mudanças não aprovadas; remoção de histórico Git sem autorização explícita.

## Pré-requisitos
Etapa 02 e aprovação do usuário

## Subetapas
- 03.1 Plano de migração segura por item
- 03.2 Aplicação incremental dos itens aprovados
- 03.3 Verificação em ambiente de teste

## Entregáveis
Configuração endurecida, com procedimento de implantação documentado.

## Arquivos e componentes envolvidos
A definir após a Etapa 02 (provável: `sme/settings.py`, documentação de deploy).

## Critérios de aceitação
- [x] Cada item aprovado aplicado e testado (SQLite).
- [ ] Procedimento de implantação e reversão documentado.
- [ ] Nenhuma regressão na suíte.

## Plano de testes
Suíte completa, `check --deploy`, teste manual de login e funcionalidades afetadas.

## Riscos e dependências
Interromper o acesso de usuários ou invalidar sessões e inscrições existentes se aplicado sem coordenação.

## Histórico de execução e checkpoint relacionado
- 17/12/2026, commit `9ec0088`: `SECRET_KEY` e `ALLOWED_HOSTS` passam a vir do ambiente, sem valor padrão; chaves VAPID somente por variáveis de ambiente (arquivos locais só com `DEBUG=True`); `iniciar_registros.py` não gera chaves em produção; arquivos de chaves e backups fora do controle de versão (`.gitignore`); remoção de código morto (`push_utils.py`, conversão de imagem para docx) e de dependências sem uso (`django-filter`, `pandas`, `numpy`, `python-docx`, `pytesseract`, `maskpass`).
- Testes: `check` sem erros (1 aviso do CKEditor 4); 10 testes OK (SQLite).

## Estado atual e próxima ação
- **Status:** EM TESTES
- **Próxima ação:** validar a implantação no ambiente de produção (variáveis de ambiente definidas, login e notificações) e documentar o procedimento de implantação e reversão.
