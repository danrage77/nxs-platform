# Configuração do Google

## Gmail real

Você pode usar OAuth de usuário.

Variáveis no `.env`:

- `GOOGLE_CLIENT_SECRET_FILE`
- `GOOGLE_TOKEN_FILE`
- `GOOGLE_GMAIL_QUERY`

## Google Sheets real

Você pode usar Service Account ou OAuth, dependendo do cenário.

Variáveis no `.env`:

- `GOOGLE_SERVICE_ACCOUNT_FILE`
- `GOOGLE_SHEETS_SPREADSHEET_ID`
- `GOOGLE_SHEETS_WORKSHEET`

## Observação

Nesta versão inicial, o projeto já funciona em `mock` sem credenciais.

O modo real foi deixado em uma forma inicial, para ser expandido com segurança.
