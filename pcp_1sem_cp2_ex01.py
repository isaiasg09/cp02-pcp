# Exercício 1
cod_estado = int(input("Digite o código de estado de origem: "))
peso = float(input("Digite o peso da carga (ton): "))
codigo = int(input("Digite o código da carga: "))

peso_convertido = peso*1000
preco_carga=0

if(codigo>=10 and codigo<=20) :
    preco_carga=peso_convertido*100

elif (codigo>20 and codigo<=30) :
    preco_carga=peso_convertido*250

elif (codigo>30 and codigo<=40) :
    preco_carga=peso_convertido*340
else:
    print("Código de estado deve ser 10 a 40")

print(f"Peso em kg: {peso_convertido}")
print(f"Preço da carga: R${preco_carga}")

imposto=0
match cod_estado:
    case 1:
        imposto=preco_carga*0.35

    case 2:
        imposto=preco_carga*0.25

    case 3:
        imposto=preco_carga*0.15

    case 4:
        imposto=preco_carga*0.05

    case 5:
        imposto=0

    case _:
        print("Código de estado deve ser 1 a 5")


print(f"Valor do imposto: R${imposto}")

print(f"Valor total: R${imposto+preco_carga}")