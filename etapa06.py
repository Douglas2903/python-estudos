# def soma_pares(inicio, fim):
#     total = 0
#     while inicio <= fim:
#         if inicio % 2 == 0:
#             total += inicio
#         inicio += 1

#     return total

def soma_pares(inicio, fim):
    total = 0
    for i in range(inicio, fim + 1):
        if i % 2 == 0:
            total += i
    return total

print(soma_pares(1, 10))