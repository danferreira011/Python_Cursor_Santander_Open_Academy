# Programa para contar palavras em um arquivo de texto
# Objetivo: ler um arquivo, contar o total de palavras e mostrar as 10 mais frequentes

# 1. Peça ao usuário o caminho para um arquivo de texto.
# 2. Leia o conteúdo do arquivo.
# 3. Separe em palavras.
# 4. Conte o número total de palavras.
# 5. (Opcional) Exibe as 10 palavras mais frequentes e sua contagem.

arquivo = input("Digite o caminho para o arquivo de texto: ")  # entrada do usuário com o caminho do arquivo

try:
    with open(arquivo, 'r', encoding='utf-8') as f:  # abre o arquivo em UTF-8 para suportar acentos
        texto = f.read()
except FileNotFoundError:
    print(f"Arquivo não encontrado: {arquivo}")  # tratamento simples caso o caminho seja inválido
    exit(1)

# Separe o conteúdo em palavras
import re
# Regex \b\w+\b captura "palavras" compostas por caracteres alfanuméricos entre limites de palavra
# O uso de capitalize() normaliza a primeira letra do texto, mas não altera a contagem geral de tokens
palavras = re.findall(r'\b\w+\b', texto.capitalize())
total_palavras = len(palavras)
print(f"O arquivo contém {total_palavras} palavras.")

from collections import Counter
contador = Counter(palavras)  # mapeia cada palavra para sua frequência
mais_comuns = contador.most_common(10)  # retorna uma lista (palavra, contagem) das 10 mais frequentes
print("\nAs 10 palavras mais frequentes:")
for palavra, contagem in mais_comuns:
    print(f"{palavra}: {contagem}")