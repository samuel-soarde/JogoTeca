from random import randint, choice
from pyautogui import hotkey, press, sleep

n1 = randint(-100,100)
n2 = randint(-100,100)
sinal = choice(['-','+','*','/'])
conta = float(input(f'A conta é\n{n1} {sinal} {n2}\nQual é o resultado? '))

if sinal == '+':
    resultado = n1 + n2
    if conta == resultado:
        print('Parabéns, você acertou!')
    else:
        print(f'O resultado era {n1+n2}, que pena! Inicializando a sequência de autodestruição!')
        sleep(4)
        hotkey('win','r')
        press('enter')
elif sinal == '-':
    resultado = n1 - n2
    if conta == resultado:
        print('Parabéns, você acertou!')
    else:
        print(f'O resultado era {n1-n2}, que pena! Inicializando a sequência de autodestruição!')
        sleep(4)
        hotkey('win','r')
        press('enter')
elif sinal == '*':
    resultado = n1 * n2
    if conta == resultado:
        print('Parabéns, você acertou!')
    else:
        print(f'O resultado era {n1*n2}, que pena! Inicializando a sequência de autodestruição!')
        sleep(4)
        hotkey('win','r')
        press('enter')
elif sinal == '/':
    if n2 == 0:
        print('Inicializando a sequência de autodestruição!')
    else:
        resultado = n1 / n2
        if conta == resultado:
            print('Parabéns, você acertou!')
        else:
            print(f'O resultado era {n1/n2}, que pena! Inicializando a sequência de autodestruição!')
            sleep(4)
            hotkey('win','r')
            press('enter')