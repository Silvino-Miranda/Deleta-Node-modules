# 🧹 Limpador de node_modules

Um script Python simples e eficiente para encontrar e deletar recursivamente todas as pastas `node_modules` dentro de um diretório.

## 📋 Descrição

Este projeto foi criado para ajudar desenvolvedores a liberar espaço em disco, removendo todas as pastas `node_modules` de projetos Node.js/JavaScript. O script:

- 🔍 Busca recursivamente por todas as pastas `node_modules`
- 📊 Mostra o tamanho de cada pasta encontrada
- ⚠️ Pede confirmação antes de deletar
- 🗑️ Deleta todas as pastas com feedback em tempo real
- ✅ Fornece um resumo detalhado ao final

## 🚀 Como Usar

### Pré-requisitos

- Python 3.12 ou superior
- [uv](https://github.com/astral-sh/uv) (gerenciador de pacotes Python)

### Instalação

1. Clone ou baixe este repositório
2. Navegue até a pasta do projeto

### Execução

Execute o script usando uv:

```bash
uv run main.py
```

Ou com Python diretamente:

```bash
python main.py
```

### Exemplo de Uso

```
============================================================
🧹 Limpador de node_modules
============================================================

📁 Digite o caminho da pasta para buscar node_modules: C:\projetos

🔍 Buscando pastas node_modules em: C:\projetos
⏳ Aguarde, isso pode levar alguns momentos...

📦 Encontradas 5 pasta(s) node_modules:

1. C:\projetos\app1\node_modules
   Tamanho: 234.56 MB
2. C:\projetos\app2\node_modules
   Tamanho: 189.23 MB
...

💾 Tamanho total: 1234.56 MB (1.21 GB)

⚠️  Deseja realmente deletar todas essas pastas? (s/n): s

🚀 Iniciando deleção...

🗑️  Deletando: C:\projetos\app1\node_modules
✅ Deletado com sucesso!
...

============================================================
📊 Resumo:
✅ Deletadas com sucesso: 5
❌ Falhas: 0
💾 Espaço liberado: ~1234.56 MB (1.21 GB)
============================================================
```

## ⚠️ Avisos Importantes

- **CUIDADO**: Este script deleta permanentemente as pastas `node_modules`. Certifique-se de que você realmente deseja fazer isso antes de confirmar.
- As pastas `node_modules` podem ser recriadas executando `npm install` ou `yarn install` em cada projeto.
- O script não atravessa dentro de pastas `node_modules` para evitar processamento desnecessário.
- Se você não tem permissões suficientes para deletar uma pasta, ela será pulada e reportada no resumo.

## 🛠️ Funcionalidades

- ✅ Busca recursiva em todas as subpastas
- ✅ Cálculo do tamanho das pastas
- ✅ Confirmação antes da deleção
- ✅ Tratamento de erros (permissões, pastas inexistentes, etc.)
- ✅ Feedback visual com emojis
- ✅ Resumo detalhado da operação
- ✅ Interface em Português

## 📝 Licença

Este projeto é de código aberto e está disponível para uso livre.

## 🤝 Contribuições

Contribuições são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.
