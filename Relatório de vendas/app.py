import pandas as pd
import matplotlib.pyplot as plt
import os
from typing import Tuple, Dict, Any


def carregar_dados(caminho_arquivo: str) -> pd.DataFrame:
    """
    Carrega e processa os dados de vendas do arquivo CSV.
    
    Args:
        caminho_arquivo: Caminho para o arquivo CSV
        
    Returns:
        DataFrame processado com dados de vendas
        
    Raises:
        FileNotFoundError: Se o arquivo não for encontrado
        Exception: Para outros erros de processamento
    """
    if not os.path.exists(caminho_arquivo):
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho_arquivo}")
    
    try:
        df = pd.read_csv(caminho_arquivo)
        df['data'] = pd.to_datetime(df['data'])
        df['mes'] = df['data'].dt.to_period('M')
        df['receita'] = df['quantidade'] * df['preço']
        return df
    except Exception as e:
        raise Exception(f"Erro ao processar dados: {str(e)}")


def calcular_vendas_por_mes(df: pd.DataFrame) -> pd.DataFrame:
    """
    Calcula o total de vendas por mês.
    
    Args:
        df: DataFrame com dados de vendas
        
    Returns:
        DataFrame com vendas agrupadas por mês
    """
    vendas_por_mes = df.groupby('mes').apply(lambda d: (d['quantidade'] * d['preço']).sum(), include_groups=False)
    return vendas_por_mes.reset_index(name='total_vendas')


def analisar_produtos(df: pd.DataFrame) -> Dict[str, Any]:
    """
    Analisa os produtos mais vendidos e com maior receita.
    
    Args:
        df: DataFrame com dados de vendas
        
    Returns:
        Dicionário com análises dos produtos
    """
    vendas_prod = df.groupby('produto').agg({
        'quantidade': 'sum',
        'receita': 'sum'
    })
    
    produto_mais_vendido = vendas_prod['quantidade'].idxmax()
    produto_maior_receita = vendas_prod['receita'].idxmax()
    
    return {
        'vendas_por_produto': vendas_prod,
        'mais_vendido': {
            'produto': produto_mais_vendido,
            'quantidade': vendas_prod.loc[produto_mais_vendido, 'quantidade']
        },
        'maior_receita': {
            'produto': produto_maior_receita,
            'receita': vendas_prod.loc[produto_maior_receita, 'receita']
        }
    }


def gerar_grafico_vendas_mensais(vendas_por_mes: pd.DataFrame, salvar: bool = True) -> None:
    """
    Gera gráfico de vendas por mês.
    
    Args:
        vendas_por_mes: DataFrame com vendas por mês
        salvar: Se deve salvar o gráfico em arquivo
    """
    plt.figure(figsize=(10, 6))
    vendas_por_mes.plot(kind='bar', x='mes', y='total_vendas', legend=False)
    
    plt.title("Vendas por Mês", fontsize=14, fontweight='bold')
    plt.xlabel("Mês", fontsize=12)
    plt.ylabel("Vendas (R$)", fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    if salvar:
        plt.savefig("vendas_por_mes.png", dpi=300, bbox_inches='tight')
    
    plt.show()


def gerar_grafico_top_produtos(vendas_prod: pd.DataFrame, top_n: int = 5, salvar: bool = True) -> None:
    """
    Gera gráfico dos produtos com maior receita.
    
    Args:
        vendas_prod: DataFrame com vendas por produto
        top_n: Número de produtos para exibir
        salvar: Se deve salvar o gráfico em arquivo
    """
    top_produtos = vendas_prod.nlargest(top_n, 'receita')
    
    plt.figure(figsize=(10, 6))
    plt.bar(top_produtos.index, top_produtos['receita'], color='skyblue', edgecolor='navy')
    
    plt.title(f"Top {top_n} Produtos por Receita", fontsize=14, fontweight='bold')
    plt.ylabel("Receita (R$)", fontsize=12)
    plt.xlabel("Produto", fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()
    
    if salvar:
        plt.savefig("top5_produtos.png", dpi=300, bbox_inches='tight')
    
    plt.show()


def exibir_relatorio(vendas_por_mes: pd.DataFrame, analise_produtos: Dict[str, Any]) -> None:
    """
    Exibe relatório completo de vendas.
    
    Args:
        vendas_por_mes: DataFrame com vendas por mês
        analise_produtos: Dicionário com análise de produtos
    """
    print("=" * 50)
    print("RELATÓRIO DE VENDAS")
    print("=" * 50)
    
    print("\n📊 VENDAS POR MÊS:")
    print(vendas_por_mes.to_string(index=False))
    
    print(f"\n🏆 PRODUTO MAIS VENDIDO:")
    mais_vendido = analise_produtos['mais_vendido']
    print(f"   {mais_vendido['produto']} - {mais_vendido['quantidade']} unidades")
    
    print(f"\n💰 PRODUTO COM MAIOR RECEITA:")
    maior_receita = analise_produtos['maior_receita']
    print(f"   {maior_receita['produto']} - R$ {maior_receita['receita']:.2f}")
    
    print("\n" + "=" * 50)


def main():
    """
    Função principal que executa toda a análise de vendas.
    """
    try:
        # Carregar e processar dados
        df = carregar_dados('produtos.csv')
        
        # Calcular métricas
        vendas_por_mes = calcular_vendas_por_mes(df)
        analise_produtos = analisar_produtos(df)
        
        # Exibir relatório
        exibir_relatorio(vendas_por_mes, analise_produtos)
        
        # Gerar gráficos
        gerar_grafico_vendas_mensais(vendas_por_mes)
        gerar_grafico_top_produtos(analise_produtos['vendas_por_produto'])
        
    except FileNotFoundError as e:
        print(f"❌ Erro: {e}")
    except Exception as e:
        print(f"❌ Erro inesperado: {e}")


if __name__ == "__main__":
    main()
