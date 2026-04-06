# NXS Platform

**NXS Platform** é uma base open source para ERP/CRM modular com automação e IA.

A proposta desta versão inicial é nascer pequena, mas com arquitetura pronta para crescer:

- motor central em Python
- módulos ativáveis por configuração
- barramento de eventos interno
- motor de IA assistida
- integração inicial com Gmail e Google Sheets
- comentários em português
- estrutura pensada para GitHub e contribuição de outros desenvolvedores

## Visão

O NXS foi desenhado para servir como plataforma multiempresa, multissetor e multipaís.

Setores visados:

- escolas particulares
- supermercados
- lojas em geral
- pizzarias
- restaurantes
- agências de viagens
- empreiteiras

## O que já vem nesta versão

- `module_manager` real com descoberta, dependências e ciclo de vida
- `event_bus` real com assinatura, publicação e histórico simples
- `ai_runtime` real com classificação, extração e sugestão de próxima ação
- módulo funcional de `crm`
- módulo funcional de `atendimento`
- integração inicial com Gmail
- integração inicial com Google Sheets
- modo `mock` para testar sem credenciais
- documentação para GitHub
- testes básicos

## Estrutura principal

```text
nxs-platform/
├── app/
├── core/
├── integrations/
├── modules/
├── shared/
├── docs/
├── scripts/
└── tests/
```

## Requisitos

- Python 3.11+
- acesso a internet e credenciais Google apenas quando quiser usar integrações reais

## Instalação rápida

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e .
cp .env.example .env
python -m app.main
```

## Demo local sem API do Google

O projeto já está configurado para funcionar em modo `mock` por padrão.

```bash
python -m app.main
```

Isso vai:

1. carregar módulos ativos
2. ler mensagens simuladas do Gmail mock
3. classificar as mensagens
4. criar leads no CRM quando fizer sentido
5. gravar o resultado em uma planilha mock em JSON

## Integração real com Gmail e Google Sheets

Leia:

- `docs/GOOGLE_SETUP.md`
- `docs/ARCHITECTURE.md`
- `docs/NEXT_STEPS.md`
- `docs/GITHUB_GUIDE.md`

## Como trocar para integração real

Edite `app/settings.yaml`:

```yaml
integracoes:
  gmail:
    enabled: true
    mode: real
  google_sheets:
    enabled: true
    mode: real
```

Depois configure os caminhos das credenciais no `.env`.

## Comandos úteis

Executar aplicação:

```bash
python -m app.main
```

Executar demonstração assistida:

```bash
python scripts/demo_run.py
```

Rodar testes:

```bash
pytest
```

## Publicar no GitHub

Veja `docs/GITHUB_GUIDE.md`.

## Roadmap resumido

- v0.1: core, CRM, atendimento, Gmail/Sheets inicial
- v0.2: FastAPI, banco, autenticação, painel web
- v0.3: filas, auditoria avançada, multiempresa real
- v0.4: verticais por setor
- v1.0: country packs, fiscal, workflows avançados

## Licença

MIT
