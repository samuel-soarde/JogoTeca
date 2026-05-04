from random import randint


def par_impar():
    computador = randint(0,10)
    vermelho = '\033[31m'
    verde = '\033[32m'
    rosa = '\033[35m'
    limpa = '\033[m'
    x = '-=-' * 20

    print(f"""{rosa}
                                _                            
                                (_)                           
_ __   __ _ _ __     ___  _   _   _ _ __ ___  _ __   __ _ _ __ 
| '_ \ / _` | '__|   / _ \| | | | | | '_ ` _ \| '_ \ / _` | '__|
| |_) | (_| | |     | (_) | |_| | | | | | | | | |_) | (_| | |   
| .__/ \__,_|_|      \___/ \__,_| |_|_| |_| |_| .__/ \__,_|_|   
| |                                           | |               
|_|                                           |_|               {limpa}""")


    esc = input(f'{verde}[ 1 ] par\n[ 2 ] impar{limpa}\nEscolha: ')
    if esc == '1':
        print(f'\n{vermelho}Então eu sou Ímpar!{limpa}')
    elif esc == '2':
        print(f'\n{vermelho}Então eu sou Par!{limpa}')
    elif esc != '1' or esc != '2':
        print('Escolha par ou impar.')
    humano = int(input(f'\nEscolha entre {verde}[ 0 ]{limpa} à {verde}[ 10 ]{limpa}\nEscolha: '))

    if humano >= 1 and humano <= 10:

        print(x)
        print(f'\033[32mHumano escolhe: {humano}\n\033[31mComputador escolhe: {computador}\033[m')
        print(x)
        esc = int(esc)

        if esc == 1: #escolha par
            res = humano + computador #somar os 2 numeros q o pc e eu escolhi
            if res % 2 == 0: #se for par, eu venço
                print(f'{verde}Você{limpa} venceu!')
            else: #se for impar, eu perco
                print(f'O {vermelho}Computador{limpa} venceu!')

        elif esc == 2: #escolha impar
            res = humano + computador #somar os 2 numeros q o pc e eu escolhi
            if res % 2 == 1: #se for impar, eu venço
                print(f'{verde}Você{limpa} venceu!')
            else: #se for par, eu perco
                print(f'O {vermelho}Computador{limpa} venceu!')

    else:
        print(f'{rosa}Escolha entre 0 à 10{limpa}')
        exit()

