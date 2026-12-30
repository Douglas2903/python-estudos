def classificar(variacao):
    if variacao < 0:
        return "queda"
    elif variacao == 0:
        return "estável"
    else:
        return "alta"

print(classificar(5))
print(classificar(-2))
print(classificar(0))