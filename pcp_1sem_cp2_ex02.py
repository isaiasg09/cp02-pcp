# Exercício 2
a = int(input("Digite o primeiro valor: "))
b = int(input("Digite o segundo valor: "))
c = int(input("Digite o terceiro valor: "))

valores = [a, b, c]

maior = a
menor = a

for x in valores:
    if x > maior:
        maior = x
    if x < menor:
        menor = x

a = maior
c = menor

for x in valores:
    if x != maior and x != menor:
        b = x
        break

print(f"Após ordenar: a={a}, b={b}, c={c}")

# Verificação de triângulo
if a >= b + c:
    print("NAO FORMA TRIANGULO")
else:
    if a**2 == b**2 + c**2:
        print("TRIANGULO RETANGULO")
    elif a**2 > b**2 + c**2:
        print("TRIANGULO OBTUSANGULO")
    else:
        print("TRIANGULO ACUTANGULO")

    if a == b == c:
        print("TRIANGULO EQUILATERO")
    elif a == b or b == c or a == c:
        print("TRIANGULO ISOSCELES")