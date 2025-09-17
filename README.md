# 🐍 Projeto Python - Exercícios e Aplicações

Este repositório contém uma coleção diversificada de projetos Python desenvolvidos durante o treinamento da Santander Open Academy, incluindo exercícios básicos, aplicações desktop e web, e sistemas de análise de dados.

## 📚 Índice

- [Scripts Básicos](#-scripts-básicos)
- [Aplicações Desktop](#-aplicações-desktop)
- [Aplicações Web](#-aplicações-web)
- [Análise de Dados](#-análise-de-dados)
- [Instalação e Configuração](#-instalação-e-configuração)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Requisitos](#-requisitos)

---

## 🎯 Scripts Básicos

### 📝 Contador de Palavras (`contador.py`)

**Descrição**: Analisa arquivos de texto, contando palavras e identificando as mais frequentes.

**Funcionalidades**:

- Lê arquivos de texto em UTF-8
- Conta o total de palavras
- Exibe as 10 palavras mais frequentes
- Tratamento de erros para arquivos não encontrados

**Como usar**:

```bash
python contador.py
# Digite o caminho do arquivo quando solicitado
```

### 🔢 FizzBuzz (`fizzbuzz.py`)

**Descrição**: Implementação clássica do algoritmo FizzBuzz para números de 1 a 50.

**Regras**:

- Múltiplos de 3: "Fizz"
- Múltiplos de 5: "Buzz"
- Múltiplos de 3 e 5: "FizzBuzz"
- Outros números: o próprio número

**Como usar**:

```bash
python fizzbuzz.py
```

### 🎮 Jogo de Adivinhação (`jogo_adivinha.py`)

**Descrição**: Jogo interativo onde o usuário tenta adivinhar um número aleatório entre 1 e 100.

**Funcionalidades**:

- Geração de número aleatório
- Dicas "Maior" ou "Menor"
- Contagem de tentativas
- Tratamento de entrada inválida

**Como usar**:

```bash
python jogo_adivinha.py
```

### 📐 Exercício de Quadrados (`exercício_de_completar_automático.py`)

**Descrição**: Função que retorna os quadrados dos primeiros n números naturais.

**Funcionalidades**:

- Função `quadrados(n)` que calcula quadrados
- Exemplo com os 10 primeiros números

**Como usar**:

```bash
python "exercício_de_completar_automático.py"
```

---

## 🖥️ Aplicações Desktop

### 📝 Editor de Notas (`Aplicativo de desktop Thinker/`)

**Descrição**: Aplicação desktop completa para edição de texto usando Tkinter.

**Funcionalidades**:

- Interface gráfica intuitiva
- Abrir arquivos de texto (.txt)
- Salvar arquivos com diálogo
- Suporte a UTF-8
- Menu de arquivo com opções básicas

**Tecnologias**: Python, Tkinter

**Como usar**:

```bash
cd "Aplicativo de desktop Thinker"
python app.py
```

**Recursos**:

- Área de texto expansível
- Menu "Arquivo" com opções: Abrir, Salvar, Sair
- Tratamento de erros para operações de arquivo
- Interface responsiva (600x400)

---

## 🌐 Aplicações Web

### ✅ Gerenciador de Tarefas Flask (`Gerenciador de Tarefas Flask/`)

**Descrição**: Aplicação web simples para gerenciamento de tarefas usando Flask.

**Funcionalidades**:

- Adicionar novas tarefas
- Marcar tarefas como concluídas
- Lista organizada (tarefas pendentes primeiro)
- Interface web responsiva
- Armazenamento em memória durante execução

**Tecnologias**: Python, Flask, HTML, Jinja2

**Como usar**:

```bash
cd "Gerenciador de Tarefas Flask"
python app.py
# Acesse http://localhost:5000 no navegador
```

**Estrutura**:

- `app.py`: Lógica da aplicação Flask
- `templates/index.html`: Interface HTML com Jinja2

**Recursos**:

- Sistema de IDs únicos para tarefas
- Classificação automática (pendentes primeiro)
- Formulário para adicionar tarefas
- Links para completar tarefas

---

## 📊 Análise de Dados

### 📈 Relatório de Vendas (`Relatório de vendas/`)

**Descrição**: Sistema completo de análise de dados de vendas com geração de relatórios e gráficos.

**Funcionalidades**:

- Carregamento e processamento de dados CSV
- Análise de vendas por mês
- Identificação de produtos mais vendidos
- Cálculo de receita por produto
- Geração de gráficos (matplotlib)
- Relatórios formatados com emojis

**Tecnologias**: Python, Pandas, Matplotlib

**Como usar**:

```bash
cd "Relatório de vendas"
python app.py
```

**Saídas geradas**:

- Relatório textual no console
- `vendas_por_mes.png`: Gráfico de vendas mensais
- `top5_produtos.png`: Gráfico dos 5 produtos com maior receita

**Estrutura modular**:

- `carregar_dados()`: Carregamento e processamento de CSV
- `calcular_vendas_por_mes()`: Agregação por mês
- `analisar_produtos()`: Análise de produtos
- `gerar_grafico_vendas_mensais()`: Gráfico de vendas
- `gerar_grafico_top_produtos()`: Gráfico de produtos
- `exibir_relatorio()`: Relatório formatado

**Dados de exemplo**:

- Arquivo `produtos.csv` com dados de vendas
- Colunas: data, produto, quantidade, preço

---

## 🛠️ Instalação e Configuração

### Pré-requisitos

- Python 3.10+ (recomendado 3.12)
- pip (gerenciador de pacotes Python)

### Ambiente Virtual (Recomendado)

**Windows PowerShell**:

```powershell
# Criar ambiente virtual
python -m venv venv

# Ativar ambiente virtual
./venv/Scripts/Activate.ps1

# Instalar dependências
pip install flask pandas matplotlib

# Para sair do ambiente
deactivate
```

**Linux/macOS**:

```bash
# Criar ambiente virtual
python3 -m venv venv

# Ativar ambiente virtual
source venv/bin/activate

# Instalar dependências
pip install flask pandas matplotlib

# Para sair do ambiente
deactivate
```

### Dependências

**Para scripts básicos**: Nenhuma dependência adicional (bibliotecas padrão)

**Para aplicações web**:

```bash
pip install flask
```

**Para análise de dados**:

```bash
pip install pandas matplotlib
```

---

## 📁 Estrutura do Projeto

```
📦 Projeto Python
├── 📄 README.md                                    # Este arquivo
├── 📄 contador.py                                  # Contador de palavras
├── 📄 fizzbuzz.py                                  # Algoritmo FizzBuzz
├── 📄 jogo_adivinha.py                             # Jogo de adivinhação
├── 📄 exercício_de_completar_automático.py         # Função de quadrados
├── 📄 teste_cursor.txt                             # Arquivo de teste
├── 📁 Aplicativo de desktop Thinker/               # Editor de notas
│   └── 📄 app.py                                   # Aplicação Tkinter
├── 📁 Gerenciador de Tarefas Flask/                # App web de tarefas
│   ├── 📄 app.py                                   # Aplicação Flask
│   └── 📁 templates/                               # Templates HTML
│       └── 📄 index.html                           # Interface web
├── 📁 Relatório de vendas/                         # Sistema de análise
│   ├── 📄 app.py                                   # Código principal
│   ├── 📄 produtos.csv                             # Dados de vendas
│   ├── 📄 README.md                                # Documentação específica
│   ├── 📄 vendas_por_mes.png                       # Gráfico gerado
│   └── 📄 top5_produtos.png                        # Gráfico gerado
└── 📁 venv/                                        # Ambiente virtual (ignorar no Git)
```

---

## ⚙️ Requisitos

### Sistema Operacional

- Windows 10/11
- Linux (Ubuntu, CentOS, etc.)
- macOS 10.14+

### Python

- Versão mínima: 3.10
- Versão recomendada: 3.12
- pip (gerenciador de pacotes)

### Bibliotecas Python

- **Padrão**: `tkinter`, `random`, `re`, `collections`
- **Flask**: `flask` (aplicações web)
- **Análise de dados**: `pandas`, `matplotlib`

### Recursos do Sistema

- **RAM**: Mínimo 4GB (recomendado 8GB)
- **Espaço em disco**: 500MB para ambiente virtual e dependências
- **Rede**: Necessária apenas para instalação de pacotes

---

## 🚀 Como Executar

### Scripts Básicos

```bash
# Contador de palavras
python contador.py

# FizzBuzz
python fizzbuzz.py

# Jogo de adivinhação
python jogo_adivinha.py

# Exercício de quadrados
python "exercício_de_completar_automático.py"
```

### Aplicações Desktop

```bash
# Editor de Notas
cd "Aplicativo de desktop Thinker"
python app.py
```

### Aplicações Web

```bash
# Gerenciador de Tarefas
cd "Gerenciador de Tarefas Flask"
python app.py
# Acesse: http://localhost:5000
```

### Análise de Dados

```bash
# Relatório de Vendas
cd "Relatório de vendas"
python app.py
```

---

## 📝 Observações Importantes

### Codificação de Arquivos

- Todos os scripts usam codificação UTF-8
- Suporte completo a caracteres especiais e acentos
- Compatível com textos em português

### Tratamento de Erros

- Scripts incluem tratamento básico de erros
- Mensagens de erro em português
- Validação de entrada do usuário

### Ambiente Virtual

- O diretório `venv/` deve ser ignorado no controle de versão
- Use `.gitignore` para excluir arquivos de ambiente virtual
- Sempre ative o ambiente virtual antes de executar aplicações

### Dados de Exemplo

- `teste_cursor.txt`: Arquivo de exemplo para o contador de palavras
- `produtos.csv`: Dados de vendas para análise
- Gráficos são gerados automaticamente na execução

---

## 🎓 Créditos

**Projeto desenvolvido como parte do treinamento da Santander Open Academy**

- **Curso**: [Santander Open Academy](https://lms.santanderopenacademy.com/courses/2391)
- **Foco**: Desenvolvimento Python com Cursor
- **Período**: 2024

---

## 📞 Suporte

Para dúvidas ou problemas:

1. Verifique se todas as dependências estão instaladas
2. Confirme se o Python está na versão correta
3. Ative o ambiente virtual antes de executar
4. Consulte a documentação específica de cada módulo

---

_Este projeto demonstra a evolução do aprendizado em Python, desde conceitos básicos até aplicações completas com interface gráfica e análise de dados._
