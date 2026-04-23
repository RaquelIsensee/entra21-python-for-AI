# métodos
# procedimentos
# funções

def somar(a,b):
    return a+b

def par(numero):
    return numero % 2 ==0

def antecessor(numero):
    return numero-1

print(somar(50,2))
print(par(10))
print(antecessor(8))

def fatorial(numero):
    fatorial = 1
    for i in range(2,numero+1):
        fatorial *= i
    return fatorial

print(fatorial(6))
