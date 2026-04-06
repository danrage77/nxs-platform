# Arquitetura inicial

## Princípios

1. **Core pequeno**
   - `module_manager`
   - `event_bus`
   - `ai_runtime`
   - contexto da aplicação

2. **Módulos ativáveis por configuração**
   - cada módulo possui manifesto
   - dependências explícitas
   - ciclo de vida `bootstrap`

3. **Integrações desacopladas**
   - Gmail e Google Sheets ficam fora do core
   - cada integração pode operar em `mock` ou `real`

4. **IA assistida**
   - regras simples primeiro
   - IA depois
   - score de confiança
   - revisão humana no futuro

## Fluxo da demo atual

```text
Gmail -> Atendimento -> AI Runtime -> Event Bus -> CRM -> Google Sheets
```

## Próximo nível de arquitetura

- FastAPI para API
- SQLite/PostgreSQL para persistência real
- fila assíncrona para processamento de mensagens
- autenticação e multiempresa
- painel web
