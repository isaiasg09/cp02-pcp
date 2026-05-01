# Exercício 3
cp1 = float(input("Informe a Nota do Checkpoint 1 : "))
cp2 = float(input("Informe a Nota do Checkpoint 2 : "))
cp3 = float(input("Informe a Nota do Checkpoint 3 : "))
sp1 = float(input("Informe a Nota da Sprint 1 : "))
sp2 = float(input("Informe a Nota da Sprint 2 : "))
gs = float(input("Informe a Nota da Global Solution: "))

cps=[cp1,cp2,cp3]

# Verificar menor cp
menorcp=cp1

for x in cps:
    if x < menorcp:
        menorcp = x

# Cálculo das médias
media = ((cp1 + cp2 + cp3 - menorcp + sp1 + sp2) / 4) * 0.4 + gs * 0.6
mediaPeso = media * 0.4

print(f"Média do semestre: {media:.1f}")
print(f"Média com peso: {mediaPeso:.1f}")