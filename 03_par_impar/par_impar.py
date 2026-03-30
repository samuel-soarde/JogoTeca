from random import randint
computador = randint(0,10)

vermelho = '\033[31m'
verde = '\033[32m'
limpa = '\033[m'

print("""
                                   _                            
                                  (_)                           
 _ __   __ _ _ __     ___  _   _   _ _ __ ___  _ __   __ _ _ __ 
| '_ \ / _` | '__|   / _ \| | | | | | '_ ` _ \| '_ \ / _` | '__|
| |_) | (_| | |     | (_) | |_| | | | | | | | | |_) | (_| | |   
| .__/ \__,_|_|      \___/ \__,_| |_|_| |_| |_| .__/ \__,_|_|   
| |                                           | |               
|_|                                           |_|               """)

esc = int(input(f'{verde}[ 1 ] par\n[ 2 ] impar{limpa}\nEscolha: '))

humano = int(input(f'\nEscolha entre {verde}[ 0 ]{limpa} à {verde}[ 10 ]{limpa}\nEscolha: '))



if humano >= 1 and humano <= 10:

    print('-=-'*20)
    print(f'\033[32mHumano escolhe: {humano}\n\033[31mComputador escolhe: {computador}\033[m')
    print('-=-'*20)

    if esc == 1: #par
        res = humano + computador #somar os 2 numeros q o pc e eu escolhi
        if res % 2 == 0: #se for par, eu venço
            print(f'{verde}Você{limpa} venceu!')
        else: #se for impar, eu perco
            print(f'O {vermelho}Computador{limpa} venceu!')

    elif esc == 2: #impar
        res = humano + computador #somar os 2 numeros q o pc e eu escolhi
        if res % 2 == 1: #se for impar, eu venço
            print(f'{verde}Você{limpa} venceu!')
        else: #se for par, eu perco
            print(f'O {vermelho}Computador{limpa} venceu!')

else:
    print('Escolha entre 1 à 10')
    exit()
