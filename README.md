# Gerador de Senhas (Python CLI)

Aplicação de linha de comando (CLI) desenvolvida em **Python puro** para gerar senhas seguras com `secrets` e `string`, configurar tamanho e conjuntos de caracteres, e validar a força de senhas existentes com feedback de critérios pendentes.

## Funcionalidades

- **Gerar nova senha (`1`):** Sorteia caracteres criptograficamente seguros (`secrets.choice`) de acordo com o tamanho configurado e os conjuntos ativos. Se todas as opções estiverem desativadas, exibe mensagem de erro e retorna ao menu sem encerrar o programa.
- **Definir tamanho da senha (`2`):** Permite escolher um tamanho inteiro entre **1 e 128** caracteres (padrão inicial: **10**), validando entradas inválidas ou fora da faixa.
- **Ativar/Desativar conjuntos (`3` a `6`):**
  - `3`: Letras maiúsculas (`A-Z`) — inicia **ATIVADA** (`SIM`)
  - `4`: Letras minúsculas (`a-z`) — inicia **ATIVADA** (`SIM`)
  - `5`: Números (`0-9`) — inicia **ATIVADA** (`SIM`)
  - `6`: Símbolos especiais (`string.punctuation`) — inicia **DESATIVADA** (`NÃO`)
  - Ao escolher ativar ou desativar, informa o estado atual e avisa caso a opção já esteja no estado desejado.
- **Validar força de uma senha (`7`):** Avalia comprimento (`>= 8` e `>= 12`), letras minúsculas, letras maiúsculas, números e símbolos especiais, classificando como **Fraca**, **Média** ou **Forte** (ou **Inválida** se vazia) e listando sugestões do que falta.
- **Sair (`8`):** Encerra a aplicação de forma limpa.

## Estrutura do projeto

```text
gerador-de-senhas/
├── src/
│   └── gerador_senhas.py
├── .gitignore
└── README.md
```

## Como executar

### Opção 1: Executável pronto para Windows (`.zip` na Release)

1. Acesse a aba **[Releases](../../releases)** deste repositório e baixe o arquivo `.zip` da versão mais recente.
2. Extraia o conteúdo do `.zip` para uma pasta no computador.
3. Abra o **Prompt de Comando (CMD)** dentro da pasta extraída (ou dê duplo clique no `.exe`) e execute `gerador-de-senhas.exe`.

### Opção 2: Rodando pelo código-fonte (Python 3)

1. Clone o repositório e entre na pasta do projeto:
   ```bash
   git clone [https://github.com/David-Andrius/gerador-de-senhas.git](https://github.com/David-Andrius/gerador-de-senhas.git)
   cd gerador-de-senhas
   ```
2. Execute o script em Python:
   ```bash
   python src/gerador_senhas.py
   ```

## Gerando o executável localmente (PyInstaller)

Caso queira compilar o `.exe` e compactar em `.zip` no Windows (PowerShell):

```powershell
pyinstaller --onefile --name gerador-de-senhas src/gerador_senhas.py
Compress-Archive -Path dist\gerador-de-senhas.exe -DestinationPath dist\gerador-de-senhas-win64.zip -Force
```