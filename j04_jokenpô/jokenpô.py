import random
from time import sleep

def jokenpo():
    vermelho = '\033[31m'
    verde = '\033[32m'
    amarelo = '\033[33m'
    rosa = '\033[35m'
    limpa = '\033[m'


    print(f"""{amarelo}
                                                 ▄▀▀▄   
 ▄▄▄▄▄▄▄ ▄▄▄▄▄▄▄     ▄▄▄▄    ▄▄▄▄▄▄▄ ▄▄▄   ▄▄▄  ▄▄▄▄▄▄▄ 
███▀▀▀▀▀ ███▀▀███▄ ▄██▀▀██▄ ███▀▀▀▀▀ ███   ███ ███▀▀▀▀▀ 
███▄▄    ███▄▄███▀ ███  ███ ███      █████████ ███▄▄    
███      ███▀▀██▄  ███▀▀███ ███      ███▀▀▀███ ███      
▀███████ ███  ▀███ ███  ███ ▀███████ ███   ███ ▀███████ 
                                                        
                                                        \033[m""")


    opcoes = ['Leão', 'Caçador', 'Espingarda']
    print('Vamos jogar jokenpô? Mas usaremos Leão, Caçador e Espingarda!')
    print(f'{vermelho}Leão vence do Caçador, Caçador vence da Espingarda e a Espingarda vence do Leão.{limpa}')
    pc = random.choice(['Leão','Caçador','Espingarda'])

    vc = opcoes[int(input(f"""{rosa}[ 1 ] Leão
[ 2 ] Caçador
[ 3 ] Espingarda
    {limpa}
Escolha: """)) - 1]

    print(f'{amarelo}-=-'*20)
    print(f'{limpa}COMPUTADOR ESCOLHE -> {vermelho}{pc}{limpa}\nVOCÊ ESCOLHEU -> {verde}{vc.capitalize()}{limpa}')
    print(f'{amarelo}-=-'*20)

    print('E')
    sleep(0.8)
    print('RA')
    sleep(0.8)
    print(f'CHÊ!{limpa}')
    sleep(0.8)
    if vc == 'Leão':
        if pc == 'Leão':
            print(F'{rosa}EMPATE!{limpa}')
        elif pc == 'Espingarda':
            print(f'{vermelho}Você perdeu!{limpa}')
        else:
            print(f'{verde}Você venceu!{limpa}')

    if vc == 'Caçador':
        if pc == 'Caçador':
            print(F'{rosa}EMPATE!{limpa}')
        elif pc == 'Leão':
            print(f'{vermelho}Você perdeu!{limpa}')
        else:
            print(f'{verde}Você venceu!{limpa}')

    if vc == 'Espingarda':
        if pc == 'Espingarda':
            print(F'{rosa}EMPATE!{limpa}')
        elif pc == 'Caçador':
            print(f'{vermelho}Você perdeu!{limpa}')
        else:
            print(f'{verde}Você venceu!{limpa}')
