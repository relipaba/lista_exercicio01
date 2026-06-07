print("Isso ira verificar a maior sequencia na sual lista")
listaQntd = int(input("Digite o numero de itens na lista: "))
lista = []
listaSeq = []
seqAtual = []
for i in range(1, listaQntd + 1):
    item = input("Digite o numero na posição " + str(i) + ": ")
    lista.append(item)
for i in range(len(lista) - 1):
    if int(lista[i + 1]) == int(lista[i]) + 1:
        print("inicio sequencia " + str(lista[i]))
        seqAtual.append(lista[i])
    elif int(lista[i - 1]) == int(lista[i]) - 1 and int(lista[i + 1]) != int(lista[i]) + 1:
        print("fim sequencia " + str(lista[i]))
        seqAtual.append(lista[i])
        if len(seqAtual) > len(listaSeq):
            listaSeq = seqAtual.copy()
        seqAtual.clear()
        
print("A maior sequencia tem " + str(len(listaSeq)) + " numeros, e os digitos são: " + str(listaSeq))