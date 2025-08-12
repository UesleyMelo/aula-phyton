#D_VA = 0.05
#D_VT = 0.02
#D_INSS = 0.11
#D_CRECHE = 0.12


import funcoes_funcionarios as func


sal_bruto = int(input("digite o salario do CLT: "))

va = func.calcular_va(sal_bruto)
vt = func.calcular_vt(sal_bruto)
inss = func.calcular_inss(sal_bruto)
creche = func.calcular_creche(sal_bruto)

filhos = ''

while filhos != "S" and filhos != "N":
    filhos = input("você tem filhos? (S) Sim | (N) Não: ").upper()

    if filhos != "S" and "N":
        print("Responda somente com (S) ou (N)")

auxilio_creche = 0.0
      
if filhos == "S":
    auxilio_creche = func.calcular_creche(sal_bruto)

total_desconto = func.calcular_total_desconto(va, vt, inss, auxilio_creche)

salario_liquido = func.calcular_salario_liquido(sal_bruto,va, vt, inss, auxilio_creche)

total_desconto = func.calcular_total_desconto(va, vt , inss, auxilio_creche)

salario_liquido = sal_bruto - total_desconto

print(salario_liquido)