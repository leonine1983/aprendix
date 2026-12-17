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
- [ ] Cada item aprovado aplicado e testado.
- [ ] Procedimento de implantação e reversão documentado.
- [ ] Nenhuma regressão na suíte.

## Plano de testes
Suíte completa, `check --deploy`, teste manual de login e funcionalidades afetadas.

## Riscos e dependências
Interromper o acesso de usuários ou invalidar sessões e inscrições existentes se aplicado sem coordenação.

## Histórico de execução e checkpoint relacionado
Sem execução.

## Estado atual e próxima ação
- **Status:** NÃO INICIADA
- **Próxima ação:** Aguardar a conclusão das dependências e a aprovação do usuário para iniciar.
