# Crie uma lista dos quadrados dos primeiros n números naturais
# Exemplo simples de iteração e acumulação em lista

def quadrados(n): 
    # Retorna [1^2, 2^2, ..., n^2]
    quadrados = []
    for i in range(1, n+1):
        quadrados.append(i**2)
    return quadrados

print(quadrados(10))  # imprime os quadrados dos 10 primeiros naturais


