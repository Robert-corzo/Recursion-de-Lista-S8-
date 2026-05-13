def sumaDEV(valor, lista, pos=0):
    
    if pos == len(lista):
        return 0

    
    if lista[pos] >= valor:
        return lista[pos] + sumaDEV(valor, lista, pos + 1)
    else:
        return sumaDEV(valor, lista, pos + 1)


numeros = [2, 8, 16, 24, 11, 3]

d = int(input("Ingrese un valor: "))

resultado = sumaDEV(d, numeros)

print("La suma es:", resultado)