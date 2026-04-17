import os

dir:str = '\\tmp\\exercicios\\'
arq:str = 'ex03.txt'
arq_feito:str = 'ex02.txt'
arquivo = dir + arq
arquivo_feito = dir + arq_feito

def escreve(x):
    if x % 2 != 0:
        nova_linha = str(x) + '\n'

        with open(arquivo, 'a') as file_s:
            file_s.write(nova_linha)

def ler_linhas():
    global arquivo_feito, arquivo

    with open(arquivo_feito, 'r') as file_e:
        for linha in file_e:
            x = int(linha.strip())
            escreve(x)

def main():
    global dir
    os.makedirs(dir, exist_ok=True)
    os.chmod(dir, 0o744)

    ler_linhas()

if __name__ == '__main__':
    main()