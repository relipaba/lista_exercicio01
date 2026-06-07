romanos = {
    "I": 1,
    "V": 5,
    "X": 10,
    "L": 50,
    "C": 100,
    "D": 500,
    "M": 1000,
}
conta = []

numeros = str(input("Digite um numero usando os numeros romanos "))

for numero in range(len(numeros)):
    conta.append(romanos[numeros[numero]])

for i in range(len(conta)- 1):
    if conta[i] < conta[i + 1]:
        conta[i] = conta[i] * -1
        
print(sum(conta))