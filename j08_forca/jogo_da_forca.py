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

def desenhar_forca(erro:int,letras):
    """imprime o desenho da forca dependendo da quatidade de erros"""
    limpar_tela()
    printar_titulo()
    print(rosa)
    letras_ordenadas = sorted(letras)
    if erro == 0:
        print(r"""
  ______
  |    |
  |   
  |   
  |   
  |
-----""")
        print(f"{limp}Letras usadas:",*letras_ordenadas)
    elif erro == 1:
        print(r"""
  ______
  |    |
  |   😨
  |   
  |   
  |
-----""")
        print(f"{limp}Letras usadas:",*letras_ordenadas)
    elif erro == 2:
        print(r"""
  ______
  |    |
  |   😨
  |    I
  |   
  |
-----""")
        print(f"{limp}Letras usadas:",*letras_ordenadas)
    elif erro == 3:
        print(r"""
  ______
  |    |
  |   😨
  |   /I
  |   
  |
-----""")
        print(f"{limp}Letras usadas:",*letras_ordenadas)
    elif erro == 4:
        print(r"""
  ______
  |    |
  |   😨
  |   /I\
  |   
  |
-----""")
        print(f"{limp}Letras usadas:",*letras_ordenadas)
    elif erro == 5:
        print(r"""
  ______
  |    |
  |   😨
  |   /I\
  |   /
  |
-----""")
        print(f"{limp}Letras usadas:",*letras_ordenadas)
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
        print(f"{limp}Letras erradas:",*letras_ordenadas)
        print(f'{verm}VOCÊ PERDEU!{limp}')
    print(limp)

def gerar_tracinhos(palavra:str) -> list:
    """gera e retorna uma lista com tracinhos dependendo do tamanho da palavra"""
    tracinhos = []
    quantidade_de_letras = len(palavra)
    while len(tracinhos) < quantidade_de_letras:
        tracinhos.append('_')
    return tracinhos

def perguntar_letra(pc,letras) -> str:
    """Pergunta uma letra ao usuário"""
    pessoa = input('Digite UMA letra: ').upper()
    if pessoa == pc:
        return pessoa
    while len(pessoa) != 1 or pessoa.isnumeric():
        pessoa = input('UMA LETRA!').upper()
        if pessoa == pc:
            break
    while pessoa in letras:
        pessoa = input('DIGITE OUTRA LETRA: ').upper()
        if pessoa == pc:
            break
    return pessoa

def comparar_listas(pessoa,palavra, tracinhos):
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

def vencer(palavra):
    print(f'Você VENCEU!\nA palavra era: {palavra}')
    print('PARABÉNS!')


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
    printar_titulo()
    input('                       APERTE ENTER PARA COMEÇAR')
    limpar_tela()
    #Inicio do jogo
    erro = 0
    letras = []
    #setando variáveis
    palavra_escolhida = escolher_palavra()
    print(limp) #tirar a cor
    tracinhos = gerar_tracinhos(palavra_escolhida)
    desenhar_forca(erro,letras)
    while True:
        print(*tracinhos)
        print(f'A palavra tem {len(palavra_escolhida)} letras.')
        #informações sobre a palvra
        letra = perguntar_letra(palavra_escolhida,letras)
        comparacao = comparar_listas(letra,palavra_escolhida,tracinhos)
        if letra == palavra_escolhida:
            vencer(palavra_escolhida)
            break
        #se a variável letra for igual à palavra_escolhida, vence
        elif ''.join(tracinhos) == palavra_escolhida:
            vencer(palavra_escolhida)
            break
        #se a junção de todas as letras for igual à palavra_escolhida, vence
        elif comparacao == False:
            erro += 1
            letras.append(letra) #lista para mostrar as letras já usadas
            if erro >= 6:
                desenhar_forca(erro,letras)
                print('A palavra é:',palavra_escolhida)
                break
                #se errar 6 vezes, perde.
            else:
                desenhar_forca(erro,letras)
                print('Você errou!')
                #se errar, mas ter menos de 6 erros, continua.
        else:
            desenhar_forca(erro,letras)
            print('Você acertou!')
            #se acertar a letra, continua.

if __name__ == "__main__":
    jogar_forca()
