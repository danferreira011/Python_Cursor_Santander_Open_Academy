import random  # módulo para gerar números aleatórios

def jogo_adivinhacao():
    # sorteia um número inteiro no intervalo [1, 100]
    numero_secreto = random.randint(1, 100)
    tentativas = 0
    print("Bem-vindo ao jogo de adivinhação!")
    print("Tente adivinhar o número entre 1 e 100.")

    while True:
        try:
            # converte a entrada para inteiro; volta a perguntar em caso de erro
            palpite = int(input("Digite seu palpite: "))
        except ValueError:
            print("Por favor, digite um número válido.")
            continue

        tentativas += 1

        if palpite < numero_secreto:
            print("Maior!")
        elif palpite > numero_secreto:
            print("Menor!")
        else:
            print(f"Parabéns! Você acertou o número em {tentativas} tentativas.")
            break

if __name__ == "__main__":  # permite executar diretamente pelo terminal
    jogo_adivinhacao()
