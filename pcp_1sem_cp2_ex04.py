# Exercício 4 - Sistema de RH

def calcular_horas_extras(salario_base, horas):
    return salario_base * 0.015 * horas

def calcular_descontos_faltas(salario_base, faltas):
    return salario_base * 0.02 * faltas

def calcular_bonus(cargo, recebeu_bonus):
    if recebeu_bonus == 'n':
        return 0
    if cargo == 1:
        return 1000
    elif cargo == 2:
        return 500
    elif cargo == 3:
        return 300
    else:
        return 100

# Entradas
nome = input("Nome do funcionário: ")
cargo = int(input("Cargo (1-Gerente, 2-Analista, 3-Assistente, 4-Estagiário): "))
salario_base = float(input("Salário base: "))
horas_extras = int(input("Total de horas extras: "))
faltas = int(input("Total de faltas: "))
bonus = input("Recebeu bônus por desempenho? (s/n): ")

# Cálculos
acrescimo_he = calcular_horas_extras(salario_base, horas_extras)
desconto_faltas = calcular_descontos_faltas(salario_base, faltas)
valor_bonus = calcular_bonus(cargo, bonus)

total_acrescimos = acrescimo_he + valor_bonus
total_descontos = desconto_faltas
salario_final = salario_base + total_acrescimos - total_descontos

# Saída
print(f"\nFuncionário: {nome}")
print(f"Salário bruto:     R$ {salario_base:.2f}")
print(f"Total acréscimos:  R$ {total_acrescimos:.2f}")
print(f"Total descontos:   R$ {total_descontos:.2f}")
print(f"Salário final:     R$ {salario_final:.2f}")