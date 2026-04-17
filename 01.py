import os

dir:str = '\\tmp\\exercicios\\'
arq:str = 'ex01.txt'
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

def quadrado():
    for i in range(10, 151):
        x = i ** 2
        grava(x)

def main():
    global dir
    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)

    novo_arquivo()
    quadrado()

if __name__ == '__main__':
    main()