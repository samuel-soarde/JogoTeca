import os
from time import sleep
import random
verm = '\033[1;31m'
verd = '\033[1;32m'
amar = '\033[1;33m'
azul = '\033[1;34m'
limp = '\033[m'

def limpar_tela():
    os.system("color 07")
    os.system("cls")
#função pra limpar tela

def cores_tela(cor):
    codigo_cor = cores[cor]
    os.system(f"color {codigo_cor}")
    sleep(0.7)
    limpar_tela()
    sleep(0.3)
#colocar cor na tela usando o dicionario "cores"

def titulo():
    print(f"""{amar}                                                 
 ▄▄▄▄▄▄▄   ▄▄▄▄▄▄▄ ▄▄▄    ▄▄▄ ▄▄▄▄▄ ▄▄▄  ▄▄▄  ▄▄▄▄▄▄▄ 
███▀▀▀▀▀  ███▀▀▀▀▀ ████▄  ███  ███  ███  ███ █████▀▀▀ 
███       ███▄▄    ███▀██▄███  ███  ███  ███  ▀████▄  
███  ███▀ ███      ███  ▀████  ███  ███▄▄███    ▀████ 
▀██████▀  ▀███████ ███    ███ ▄███▄ ▀██████▀ ███████▀""")

cores = {'M': 'E0',#Amarelo
        'A': '90', #Azul
        'V': 'A0', #Verde
        'R': '40'} #vermelho
#dicionario de cores

def genius():
    fase = 1
    lista_cores = ['M','A','V','R']
    jogo = []
    titulo()
    print(f'\033[1;36m                   SEJA BEM-VINDO{limp}')
    input('         Pressione ENTER para começar')
    limpar_tela()

    while True:
        cor_aleatoria = random.choice(lista_cores) #cor aleatoria
        jogo.append(cor_aleatoria) #add na sequencia do jogo a cor aleatoria escolhida
        for cor_jogo in jogo:
            cores_tela(cor_jogo)
        #mostra todas as cores do jogo na sequencia
        jogador = input(f'{amar}M -> Amarelo,  {azul}A -> Azul, {verd}V -> Verde, {verm}R -> Vermelho{limp}\nDIGITE A SEQUÊNCIA: ').upper()
        lista_jogador = []
        for letra in jogador:
            lista_jogador.append(letra)
        if lista_jogador != jogo:
            print(f'{verm}Você Errou!{limp} Você perdeu na {amar}fase {fase}{limp}')
            print('A sequência era:',*jogo)
            break
        else:
            if len(jogo) >= 2:
                titulo()
                print(f'{amar}Você venceu!{limp}')
                sleep(2)
                break
            else:
                fase += 1
                print(f'Você acertou!\nFase {fase} começando')
                sleep(1)
                limpar_tela()

if __name__ == "__main__":
    genius()