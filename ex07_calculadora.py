def soma(a, b):
    return a + b

def subtracao(a, b):
    return a - b    

def calcular(a, b, operacao):
    return operacao(a, b)

print (calcular(10, 5, soma))
print (calcular(10, 5, subtracao))  
