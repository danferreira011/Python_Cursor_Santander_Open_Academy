# Relatório de Vendas - Análise Refatorada

## 📋 Descrição

Sistema de análise de vendas que processa dados de um arquivo CSV e gera relatórios e gráficos sobre o desempenho das vendas.

## 🚀 Melhorias Implementadas

### ✅ Estrutura Modular

- **Antes**: Código monolítico em um único bloco
- **Depois**: Código organizado em funções especializadas com responsabilidades bem definidas

### ✅ Tratamento de Erros

- **Antes**: Nenhum tratamento de erros
- **Depois**: Verificação de existência de arquivos e tratamento de exceções

### ✅ Documentação

- **Antes**: Comentários básicos e óbvios
- **Depois**: Docstrings completas com type hints para todas as funções

### ✅ Eliminação de Duplicação

- **Antes**: Cálculos de receita e análise de produtos duplicados
- **Depois**: Lógica centralizada e reutilizável

### ✅ Consistência de Moeda

- **Antes**: Mistura de símbolos € e R$
- **Depois**: Padronização para R$ (Real brasileiro)

### ✅ Melhorias Visuais

- **Antes**: Gráficos básicos
- **Depois**: Gráficos com melhor formatação, cores e legendas

## 🛠️ Funções Principais

### `carregar_dados(caminho_arquivo: str) -> pd.DataFrame`

Carrega e processa os dados do arquivo CSV, incluindo conversão de datas e cálculo de receita.

### `calcular_vendas_por_mes(df: pd.DataFrame) -> pd.DataFrame`

Calcula o total de vendas agrupadas por mês.

### `analisar_produtos(df: pd.DataFrame) -> Dict[str, Any]`

Analisa produtos mais vendidos e com maior receita, retornando um dicionário estruturado.

### `gerar_grafico_vendas_mensais(vendas_por_mes: pd.DataFrame, salvar: bool = True) -> None`

Gera gráfico de barras das vendas por mês.

### `gerar_grafico_top_produtos(vendas_prod: pd.DataFrame, top_n: int = 5, salvar: bool = True) -> None`

Gera gráfico dos produtos com maior receita.

### `exibir_relatorio(vendas_por_mes: pd.DataFrame, analise_produtos: Dict[str, Any]) -> None`

Exibe relatório formatado com emojis e formatação clara.

## 📊 Saída do Sistema

O sistema gera:

1. **Relatório textual** com vendas por mês e produtos destacados
2. **Gráfico de vendas mensais** (vendas_por_mes.png)
3. **Gráfico dos top 5 produtos** (top5_produtos.png)

## 🔧 Como Executar

```bash
python app.py
```

## 📁 Estrutura de Arquivos

```
Relatório de vendas/
├── app.py              # Código principal refatorado
├── produtos.csv        # Dados de vendas
├── README.md          # Esta documentação
├── vendas_por_mes.png # Gráfico gerado
└── top5_produtos.png  # Gráfico gerado
```

## 🎯 Benefícios da Refatoração

1. **Manutenibilidade**: Código mais fácil de manter e modificar
2. **Testabilidade**: Funções isoladas podem ser testadas individualmente
3. **Reutilização**: Funções podem ser reutilizadas em outros projetos
4. **Legibilidade**: Código mais claro e autodocumentado
5. **Robustez**: Tratamento adequado de erros
6. **Profissionalismo**: Padrões de código Python seguidos
