# Exercício 5 - Sistema de Financiamento

def pode_aprovar(idade, renda, valor):
    return idade >= 18 and valor < (renda*20)

def definir_taxa(parcelas):
    if parcelas <= 6:
        return 0.05
    elif parcelas <= 12:
        return 0.08
    else:
        return 0.10

def calcular_parcela(valor, taxa, parcelas):
    return valor * (taxa * (1 + taxa) ** parcelas) / ((1 + taxa) ** parcelas - 1)

def calcular_total(parcela, parcelas):
    return parcela * parcelas

def calcular_juros(total, valor):
    return total - valor

# Entradas
nome = input("Nome do cliente: ")
idade = int(input("Idade: "))
renda = float(input("Renda mensal: R$ "))
valor = float(input("Valor desejado do empréstimo: R$ "))
parcelas = int(input("Número de parcelas (3 a 24): "))

# Lógica
if not pode_aprovar(idade, renda, valor):
    print("\nEmpréstimo NEGADO.")
    if idade < 18:
        print("Motivo: cliente menor de idade.")
    else:
        print(f"Motivo: valor excede 20x a renda mensal (limite: R$ {renda * 20:.2f}).")
else:
    taxa = definir_taxa(parcelas)
    parcela = calcular_parcela(valor, taxa, parcelas)
    total = calcular_total(parcela, parcelas)
    juros = calcular_juros(total, valor)

    print(f"\nEmpréstimo APROVADO!")
    print(f"Cliente:          {nome}")
    print(f"Valor financiado: R$ {valor:.2f}")
    print(f"Taxa de juros:    {taxa * 100:.0f}% ao mês")
    print(f"Valor da parcela: R$ {parcela:.2f}")
    print(f"Total pago:       R$ {total:.2f}")
    print(f"Total de juros:   R$ {juros:.2f}")