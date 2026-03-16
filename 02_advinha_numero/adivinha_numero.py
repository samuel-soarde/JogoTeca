from random import randint
from pyautogui import sleep, hotkey, press

print("""
  /$$$$$$  /$$$$$$$  /$$$$$$ /$$    /$$ /$$$$$$ /$$   /$$ /$$   /$$  /$$$$$$        /$$   /$$ /$$   /$$ /$$      /$$ /$$$$$$$$ /$$$$$$$   /$$$$$$ 
 /$$__  $$| $$__  $$|_  $$_/| $$   | $$|_  $$_/| $$$ | $$| $$  | $$ /$$__  $$      | $$$ | $$| $$  | $$| $$$    /$$$| $$_____/| $$__  $$ /$$__  $$
| $$  \ $$| $$  \ $$  | $$  | $$   | $$  | $$  | $$$$| $$| $$  | $$| $$  \ $$      | $$$$| $$| $$  | $$| $$$$  /$$$$| $$      | $$  \ $$| $$  \ $$
| $$$$$$$$| $$  | $$  | $$  |  $$ / $$/  | $$  | $$ $$ $$| $$$$$$$$| $$$$$$$$      | $$ $$ $$| $$  | $$| $$ $$/$$ $$| $$$$$   | $$$$$$$/| $$  | $$
| $$__  $$| $$  | $$  | $$   \  $$ $$/   | $$  | $$  $$$$| $$__  $$| $$__  $$      | $$  $$$$| $$  | $$| $$  $$$| $$| $$__/   | $$__  $$| $$  | $$
| $$  | $$| $$  | $$  | $$    \  $$$/    | $$  | $$\  $$$| $$  | $$| $$  | $$      | $$\  $$$| $$  | $$| $$\  $ | $$| $$      | $$  \ $$| $$  | $$
| $$  | $$| $$$$$$$/ /$$$$$$   \  $/    /$$$$$$| $$ \  $$| $$  | $$| $$  | $$      | $$ \  $$|  $$$$$$/| $$ \/  | $$| $$$$$$$$| $$  | $$|  $$$$$$/
|__/  |__/|_______/ |______/    \_/    |______/|__/  \__/|__/  |__/|__/  |__/      |__/  \__/ \______/ |__/     |__/|________/|__/  |__/ \______/                                                                                                                                            
""")

dificuldade = input('QUAL SUA DIFICULDADE?\n1 - NOOB (1 à 10)\n   2 - Médio (1 à 20)\n      3 - Profissional (1 à 50)\n         4 - SENAI (1 à 200)\n            ')
dificuldade = dificuldade.lower()



if dificuldade == '1' or dificuldade == 'noob':
    a = randint(1,10)
    escolha = int(input(f'Escolha um número entre 1 a 10:\nDica! A raiz quadrada do meu número é {a**(1/2):.2f}\n'))
    if a == escolha:
        print('Parabéns! Seu computador não irá explodir!')
    else:
        print(f'Que pena! Eu estava pensando em {a}')
        print(f'Seu computador explodirá até dia {randint(1,30)} do mês {randint(1,12)}, as {randint(0,23)}:{randint(10,59)}:{randint(1,59)}')
        sleep(3)
        hotkey('win','r')
        press('enter')



elif dificuldade == '2' or dificuldade == 'medio' or dificuldade == 'médio':
    a = randint(1,20)
    escolha = int(input(f'Escolha um número entre 1 a 20:\nDica! A raiz quadrada do meu número é {a**(1/2):.2f}\n'))
    if a == escolha:
        print('Parabéns! Seu computador não irá explodir!')
    else:
        print(f'Que pena! Eu estava pensando em {a}')
        print(f'Seu computador explodirá até dia {randint(1,30)} do mês {randint(1,12)}, as {randint(0,23)}:{randint(10,59)}:{randint(10,59)}')
        sleep(3)
        hotkey('win','r')
        press('enter')



elif dificuldade == '3' or dificuldade == 'profissional':
    a = randint(1,50)
    escolha = int(input(f'Escolha um número entre 1 a 50:\nDica! A raiz quadrada do meu número é {a**(1/2):.2f}\n'))
    if a == escolha:
        print('Parabéns! Seu computador não irá explodir!')
    else:
        print(f'Que pena! Eu estava pensando em {a}')
        print(f'Seu computador explodirá até dia {randint(1,30)} do mês {randint(1,12)}, as {randint(0,23)}:{randint(10,59)}:{randint(1,59)}')
        sleep(3)
        hotkey('win','r')
        press('enter')



elif dificuldade == '4' or dificuldade == 'senai':
    a = randint(1,200)
    escolha = int(input(f'Escolha um número entre 1 a 200:\nDica! A raiz quadrada do meu número é {a**(1/2):.2f}\n'))
    if a == escolha:
        print('Parabéns! Seu computador não irá explodir!')
    else:
        print(f'Que pena! Eu estava pensando em {a}')
        print(f'Seu computador explodirá até dia {randint(1,30)} do mês {randint(1,12)}, as {randint(0,23)}:{randint(10,59)}:{randint(1,59)}')
        sleep(3)
        hotkey('win','r')
        press('enter')

else:
    print('Escolha um nível entre 1 à 4!')