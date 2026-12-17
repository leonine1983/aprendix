# Arquitetura

> Descreve a arquitetura **observada** em 17/12/2026 (commit `edc323e`). Itens planejados aparecem em seção separada. Sem detalhes de falhas abertas (repositório público).

## Visão geral
Monólito Django (projeto `sme`) organizado em apps por domínio, com templates server-side, arquivos estáticos servidos por WhiteNoise e implantação com Gunicorn (`Procfile`; guias de deploy em `explica_deploy/`).

## Configuração
- Python 3.12+, Django 6.1.4. Variáveis lidas com `python-decouple` (`DEBUG`, `ALLOWED_HOSTS`, `CSRF_TRUSTED_ORIGINS`, `DB_*`).
- Banco: PostgreSQL por padrão; SQLite quando `DB_SQLITE=True`.
- Idioma `pt-br`, fuso `America/Sao_Paulo`. Sessões em banco, validade de 1 hora.
- Middleware (ordem): Security, Session, Common, CSRF, Authentication, `AcessoGestaoEscolarMiddleware`, Messages, Clickjacking, WhiteNoise.

## Apps e responsabilidades
| App | Responsabilidade | Modelos (aprox.) |
|---|---|---|
| `core` | Base institucional, grupos/perfis (`core/groups`), `GroupRequiredMixin` em `core/permissions.py` | 8 |
| `gestao_escolar` | Núcleo acadêmico: alunos, turmas, notas, faltas, matrícula online; middleware de acesso por rota/perfil | 36 |
| `admin_acessos` | Login e administração de acessos (raiz `/`) | 6 |
| `rh` | Recursos humanos e funcionários | 23 |
| `modulo_professor` | Caderneta digital do professor | 9 |
| `modulo_aluno` | Acesso de alunos e responsáveis | 0 (usa modelos de `gestao_escolar`) |
| `modulo_atividadesPedagogicas` | Atividades e planos pedagógicos | 10 |
| `modulo_coordenacao` | Coordenação pedagógica | 0 |
| `merendaEscolar` | Domínio de merenda (nutrição) | 21 |
| `modulo_Merendeiras` | Operação de merenda nas escolas | 8 |
| `docsGestao_Escolar` | Boletins e documentos (por aluno, trimestre e turma) | 0 |
| `arquitetura` | Visualização do grafo da arquitetura | 0 |

## Rotas principais (`sme/urls.py`)
`/` (admin_acessos), `/admin/`, `/core/`, `/rh/`, `/sga/Sist.Gest.Aprendizagem/` (gestão escolar), `/sga/atividadesPedagogicas/`, `/administrativo/` (documentos), `/acesso_aluno/`, `/acesso_professor/`, `/nutricao_merenda/`, `/escola_merenda/`, `/ckeditor/`, `/arquitetura/`, `/sw.js` (service worker). Handlers personalizados para 400, 403, 404 e 500.

## Autenticação e autorização
Autenticação padrão do Django com perfis por grupos. Controle por rota em `gestao_escolar/middleware.py` (`PERFIS_POR_ROTA`, `ROTAS_PUBLICAS`, `ROTAS_AUTENTICADAS`) e mixin `GroupRequiredMixin` (superusuário sempre permitido). Cobertura de testes em `gestao_escolar/tests_acesso.py`. A revisão completa está planejada para a Etapa 04.

## Integrações
Notificações push (pywebpush/VAPID, service worker), editor de texto rico (django-ckeditor com upload), geração de documentos (python-docx, qrcode, pillow, pytesseract), gráficos (plotly, pandas), recursos de IA (`g4f`, `gestao_escolar/ollama_utils.py`), feriados (`holidays`).

## Armazenamento
Estáticos: `base_static/`, `static/`, `STATIC_ROOT=staticfiles/` (WhiteNoise com manifest). Mídia em `media/` (`MEDIA_ROOT`).

## Qualidade e testes
Ferramentas em `requirements-dev.txt`: `bandit`, `pip-audit`, `ruff`. Testes reais apenas em `core/tests.py` e `gestao_escolar/tests_acesso.py` (10 testes no baseline).

## Arquitetura planejada
Nenhuma mudança arquitetural aprovada até o momento. Qualquer proposta será registrada em `DECISOES-TECNICAS.md` após aprovação.
