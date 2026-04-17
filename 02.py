import os

dir:str = '\\tmp\\exercicios\\'
arq:str = 'ex02.txt'
arquivo = dir + arq

def novo_arquivo():
    global arquivo
    tipo = 'w'

    with open(arquivo, tipo) as file:
        pass

def grava(x):
    linha = str(x) + '\n'

    global arquivo
    tipo = 'a'

    with open(arquivo, tipo) as file:
        file.write(linha)

def fibo():
    N = int(input('Digite um número: '))
    A = 0
    B = 1
    C = 0

    for i in range(1, N+1):
        grava(A)
        C = A
        A = B
        B = C + B

def main():
    global dir
    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)

    novo_arquivo()
    fibo()

if __name__ == '__main__':
    main()