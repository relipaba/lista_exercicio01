i = 0
j = 0
while i > j or i == j or i < 0 or j < 0:
    i = int(input("coloque qualquer número "))
    j = int(input("Coloque um numero maior que o primeiro "))

listaI = [int(digito) for digito in str(i)]
listaJ = [int(digito) for digito in str(j)]
contagem = 0
l = 0
k = 0

while l <= len(listaJ) - 1:
    if int(listaJ[l]) == int(listaI[k]):
        contagem += 1
        k += 1
    elif int(listaJ[l]) != int(listaI[k]):
        contagem = 0
        k = 0
    l += 1
    if contagem == len(listaI):
        print(i, "é um sub número de", j)
        break