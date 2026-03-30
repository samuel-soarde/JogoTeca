from random import randint
computador = randint(0,10)
print("""
                                   _                            
                                  (_)                           
 _ __   __ _ _ __     ___  _   _   _ _ __ ___  _ __   __ _ _ __ 
| '_ \ / _` | '__|   / _ \| | | | | | '_ ` _ \| '_ \ / _` | '__|
| |_) | (_| | |     | (_) | |_| | | | | | | | | |_) | (_| | |   
| .__/ \__,_|_|      \___/ \__,_| |_|_| |_| |_| .__/ \__,_|_|   
| |                                           | |               
|_|                                           |_|               """)
esc = int(input('\033[32m[ 1 ] par\n[ 2 ] impar\033[m\nEscolha: '))
humano = int(input('Escolha entre \033[32m[ 0 ]\033[m à \033[32m[ 10 ]\033[m\n'))
print('-=-'*20)
print(f'\033[32mHumano escolhe: {humano}\n\033[31mComputador escolhe: {computador}\033[m')
print('-=-'*20)
if humano >= 1 and humano <= 10:
    if esc == 1:
        res = humano + computador
        if res % 2 == 0:
            print('O \033[32mHumano\033[m venceu!')
        else:
            print('O \033[31mComputador\033[m venceu!')

    elif esc == 2:
        res = humano + computador
        if res % 2 == 1:
            print('O \033[32mHumano\033[m venceu!')
        else:
            print('O \033[31mComputador\033[m venceu!')

else:
    print('Escolha entre 1 à 10')
