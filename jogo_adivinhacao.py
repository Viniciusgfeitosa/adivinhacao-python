import random

print("🎯 JOGO DE ADIVINHAÇÃO")
print("Estou pensando em um número de 1 a 10...")

numero_secreto = random.randint(1, 10)
tentativas = 0

while True:
    chute = int(input("Digite seu palpite: "))
    tentativas += 1

    if chute == numero_secreto:
        print(f"🎉 Parabéns! Você acertou em {tentativas} tentativas!")
        break

    elif chute < numero_secreto:
        print("📈 O número é MAIOR!")

    else:
        print("📉 O número é MENOR!")