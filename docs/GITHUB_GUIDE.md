# Como subir no GitHub

## 1. Criar o repositório

Sugestão de nome:

- `nxs-platform`

## 2. Inicializar Git

```bash
git init
git add .
git commit -m "Initial commit: NXS Platform v0.1"
```

## 3. Conectar ao repositório remoto

```bash
git remote add origin https://github.com/SEU-USUARIO/nxs-platform.git
git branch -M main
git push -u origin main
```

## 4. O que fazer logo depois

- abrir issues iniciais
- marcar labels
- escrever roadmap
- pedir ajuda em backend, integrações e UI

## 5. Issues recomendadas

- criar API com FastAPI
- salvar leads em SQLite
- implementar OAuth Gmail
- implementar gravação real em Google Sheets
- criar painel web de revisão manual
