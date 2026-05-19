#fonte: Coder Mini
#patorjk
pret = '\033[30m'
verm = '\033[31m'
verd = '\033[32m'
amar = '\033[33m'
azul = '\033[34m'
rosa = '\033[35m'
cian = '\033[36m'
limp = '\033[m'

import random
import os
from time import sleep
def limpar_tela(tempo:int=5):
    "Limpa a tela após N segundos, onde N por padrão é 5"
    sleep(tempo)
    os.system('cls')

dia = 0
while dia != 8:
    dia = random.randint(1,8)

caminho_imagem = "wedont.jpg"

while True:
    print(f"""{cian}
                                                                            
     ▄▄▄   ▄▄▄▄▄    ▄▄▄▄▄▄▄    ▄▄▄▄▄   ▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄   ▄▄▄▄   
     ███ ▄███████▄ ███▀▀▀▀▀  ▄███████▄ ▀▀▀███▀▀▀ ███▀▀▀▀▀ ███▀▀▀▀▀ ▄██▀▀██▄ 
     ███ ███   ███ ███       ███   ███    ███    ███▄▄    ███      ███  ███ 
▄▄▄  ███ ███▄▄▄███ ███  ███▀ ███▄▄▄███    ███    ███      ███      ███▀▀███ 
 ▀████▀   ▀█████▀  ▀██████▀   ▀█████▀     ███    ▀███████ ▀███████ ███  ███ 
                        {verm}Desenvolvido por: Samuel
                        Escolha do dia: {dia}

{verd}[ 1 ]{amar} - {rosa}Mad Libs
{verd}[ 2 ]{amar} - {rosa}Adivinha número
{verd}[ 3 ]{amar} - {rosa}Par ou Ímpar
{verd}[ 4 ]{amar} - {rosa}Jokenpô
{verd}[ 5 ]{amar} - {rosa}Cara ou Coroa
{verd}[ 6 ]{amar} - {rosa}Super adivinha número
{verd}[ 7 ]{amar} - {rosa}Genius
{verd}[ 8 ]{amar} - {rosa}Forca

      

{verm}[ 0 ] - Sair{limp}""")
    escolha = input('Sua escolha: ')
    if escolha == '0':
        print('Até a próxima!')
        break
    elif escolha == '1':
        from j01_mad_libs.mad_libs import mad_libs 
        mad_libs() #testado
        limpar_tela(20)
    elif escolha == '2':
        from j02_advinha_numero.adivinha_numero import adivinha_numero 
        adivinha_numero() #testado
    elif escolha == '3':
        from j03_par_impar.par_impar import par_impar
        par_impar() #testado
    elif escolha == '4':
        from j04_jokenpô.jokenpô import jokenpo
        jokenpo() #testado
    elif escolha == '5':
        from j05_cara_ou_coroa.cara_ou_coroa import cara_coroa
        cara_coroa() #testado
    elif escolha == '6': 
        from j06_adivinha_número_super.super_adivinha import super_adivinha
        super_adivinha() #testado
    elif escolha == '6':
        from j06_adivinha_número_super.super_adivinha import super_adivinha
        super_adivinha() #testado
    elif escolha == '7':
        from j07_genius.genius import genius
        genius() #testado
    elif escolha == '8':
        from j08_forca.jogo_da_forca import jogar_forca
        jogar_forca() #testado
    elif escolha == '67':
        if os.name == "nt":
            os.startfile(caminho_imagem)
        
    else:
        print('Escolha entre 1 à 8!')
        limpar_tela(1)
        continue
    limpar_tela()
