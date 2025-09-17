# FizzBuzz
# Regra: números de 1 a 50; múltiplos de 3 -> "Fizz", de 5 -> "Buzz", de ambos -> "FizzBuzz"

for i in range(1, 51):  # itera de 1 a 50 inclusive
    if i % 3 == 0 and i % 5 == 0:
        print("FizzBuzz")  # caso mais específico primeiro evita imprimir apenas Fizz ou Buzz
    elif i % 3 == 0:
        print("Fizz")
    elif i % 5 == 0:
        print("Buzz")
    else:
        print(i)