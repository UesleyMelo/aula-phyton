#aqui nao vai as refra de negocios da nossa aplicação
def calcular_inss(sal_bruto):
    return sal_bruto * 0.11


def calcular_va(sal_bruto):
    return sal_bruto * 0.05


def calcular_creche(sal_bruto):
    return sal_bruto * 0.12


def calcular_vt(sal_bruto):
    return sal_bruto * 0.02

def calcular_salario_liquido(sal_bruto, pVA, pVT, pINSS, pCRECHE):
    return sal_bruto - calcular_total_desconto(pVA, pVT, pINSS, pCRECHE)

def calcular_total_desconto(pVA, pVT, pINSS, pCRECHE):
    return pVA + pVT +pINSS + pCRECHE