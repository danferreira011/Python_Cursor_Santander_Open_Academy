## Projeto: Exercícios de Python – Santander Open Academy

Este repositório contém pequenos scripts escritos durante o treinamento de Cursor e Python da Santander Open Academy.

Referência do curso: [Santander Open Academy](https://lms.santanderopenacademy.com/courses/2391)

### Scripts incluídos

- **`contador.py`**: Lê um arquivo de texto informado pelo usuário, conta o total de palavras e exibe as 10 palavras mais frequentes.
- **`fizzbuzz.py`**: Imprime a sequência FizzBuzz de 1 a 50.
- **`jogo_adivinha.py`**: Jogo de adivinhação de número entre 1 e 100 via terminal.
- **`exercício_de_completar_automático.py`**: Exemplo de função `quadrados(n)` que retorna os quadrados dos `n` primeiros números naturais.

### Requisitos

- Python 3.10+ (recomendado 3.12)

### Ambiente virtual (opcional, recomendado)

No Windows PowerShell:

```powershell
python -m venv venv
./venv/Scripts/Activate.ps1
```

Para sair do ambiente: `deactivate`

### Como executar

- **Contador de palavras**:

```powershell
python contador.py
# Quando solicitado, informe o caminho do arquivo de texto, por exemplo:
# C:\Users\danil\Downloads\teste cursor\teste_cursor.txt
```

- **FizzBuzz (1 a 50)**:

```powershell
python fizzbuzz.py
```

- **Jogo de adivinhação**:

```powershell
python jogo_adivinha.py
```

- **Função de quadrados** (executa um exemplo imprimindo os 10 primeiros):

```powershell
python "exercício_de_completar_automático.py"
```

### Observações

- O `contador.py` lê o arquivo usando codificação UTF-8. Certifique-se de que o texto esteja em UTF-8 para melhor resultado.
- O diretório `venv/` está presente no projeto apenas para desenvolvimento local e deve ser ignorado no controle de versão.

### Estrutura do projeto

```
.
├── contador.py
├── exercício_de_completar_automático.py
├── fizzbuzz.py
├── jogo_adivinha.py
├── teste_cursor.txt
└── venv/ (ambiente virtual local – ignorar no Git)
```

### Créditos

Projeto criado como parte do treinamento da Santander Open Academy. Mais informações no portal: [link do curso](https://lms.santanderopenacademy.com/courses/2391).
