import os
from time import sleep
import random
pret = '\033[30m'
verm = '\033[31m'
verd = '\033[32m'
amar = '\033[33m'
azul = '\033[34m'
rosa = '\033[35m'
cian = '\033[36m'
limp = '\033[m'

def limpar_tela():
    """Limpar a tela do prompt"""
    os.system('cls')

def escolher_palavra() -> str:
    """Escolhe e retorna uma palavra aleatóra"""
    palavras = ['ROGERIO','GOOGLE','MICROSOFT','ANDROID','APPLE','LOGISTICA','HISTORIA','ELETROMECÂNICA',
                'RUSSIA','JAPAO','CHINA','ALEMANHA','INGLATERRA','BORRACHA','LAPIS','CARTEIRA','CADEIRA']
    return random.choice(palavras)

def desenhar_forca(erro:int):
    """imprime o desenho da forca dependendo da quatidade de erros"""
    limpar_tela()
    printar_titulo()
    print(rosa)
    if erro == 0:
        print(r"""
  ______
  |    |
  |   
  |   
  |   
  |
-----""")
    elif erro == 1:
        print(r"""
  ______
  |    |
  |   😨
  |   
  |   
  |
-----""")
    elif erro == 2:
        print(r"""
  ______
  |    |
  |   😨
  |    I
  |   
  |
-----""")
    elif erro == 3:
        print(r"""
  ______
  |    |
  |   😨
  |   /I
  |   
  |
-----""")
    elif erro == 4:
        print(r"""
  ______
  |    |
  |   😨
  |   /I\
  |   
  |
-----""")
    elif erro == 5:
        print(r"""
  ______
  |    |
  |   😨
  |   /I\
  |   /
  |
-----""")
    elif erro >= 6:
        print(f'{verm}')
        print(r"""
  ______
  |    |
  |   💀
  |   /I\
  |   /\
  |
-----""")
        print(f'VOCÊ PERDEU!{limp}')
    print(limp)

def gerar_tracinhos(palavra:str) -> list:
    """gera e retorna uma lista com tracinhos dependendo do tamanho da palavra"""
    tracinhos = []
    quantidade_de_letras = len(palavra)
    while len(tracinhos) < quantidade_de_letras:
        tracinhos.append('_')
    return tracinhos

def perguntar_letra() -> str:
    """Pergunta uma letra ao usuário"""
    pessoa = input('Digite UMA letra: ').upper()
    while len(pessoa) != 1 or pessoa.isnumeric():
        input(print('UMA LETRA!'))
    return pessoa

def comparar_listas(pessoa,palavra, erros, tracinhos):
    """Compara a palavra escolhida com a letra escolhida pelo usuário"""
    acerto = False
    for x in range(len(palavra)):
        if palavra[x] == pessoa:
            tracinhos[x] = pessoa
            acerto = True
    if acerto:
        return tracinhos
    else:
        return False



#função pro main: daq pra baixo
def printar_titulo():
    print(f"""{amar}
     ▄▄▄                        ▄▄          ▄▄▄▄▄▄▄                      
     ███                        ██         ███▀▀▀▀▀                      
     ███ ▄███▄ ▄████ ▄███▄   ▄████  ▀▀█▄   ███▄▄ ▄███▄ ████▄ ▄████  ▀▀█▄ 
▄▄▄  ███ ██ ██ ██ ██ ██ ██   ██ ██ ▄█▀██   ███▀▀ ██ ██ ██ ▀▀ ██    ▄█▀██ 
 ▀████▀  ▀███▀ ▀████ ▀███▀   ▀████ ▀█▄██   ███   ▀███▀ ██    ▀████ ▀█▄██ 
                  ██                                                     
                ▀▀▀{limp}""")
def jogar_forca():
    erro = 0
    palavra_escolhida = escolher_palavra()
    print(limp)
    tracinhos = gerar_tracinhos(palavra_escolhida)
    desenhar_forca(erro)
    while True:
        print(*tracinhos)
        letra = perguntar_letra()
        comparacao = comparar_listas(letra,palavra_escolhida,erro,tracinhos)
        if comparacao == False:
            erro += 1
            if erro >= 6:
                desenhar_forca(erro)
                print('A palavra é:',palavra_escolhida)
                break
            else:
                desenhar_forca(erro)
                print('Você errou!')
        else:
            desenhar_forca(erro)
            print('Você acertou!')


