import random
def super_adivinha():
    print("""\033[33m                                                                   ▄▀                                                                    
  ▄▄▄▄   ▄▄▄▄▄▄   ▄▄▄▄▄ ▄▄▄▄  ▄▄▄▄ ▄▄▄▄▄ ▄▄▄    ▄▄▄ ▄▄▄   ▄▄▄   ▄▄▄▄      ▄▄▄    ▄▄▄ ▄▄▄  ▄▄▄ ▄▄▄      ▄▄▄  ▄▄▄▄▄▄▄ ▄▄▄▄▄▄▄     ▄▄▄▄▄     ▄▄▄▄▄▄▄      ▄▄▄▄   
▄██▀▀██▄ ███▀▀██▄  ███  ▀███  ███▀  ███  ████▄  ███ ███   ███ ▄██▀▀██▄    ████▄  ███ ███  ███ ████▄  ▄████ ███▀▀▀▀▀ ███▀▀███▄ ▄███████▄   ▀▀▀▀████   ▄██████▄ 
███  ███ ███  ███  ███   ███  ███   ███  ███▀██▄███ █████████ ███  ███    ███▀██▄███ ███  ███ ███▀████▀███ ███▄▄    ███▄▄███▀ ███   ███      ▄██▀    ███  ███ 
███▀▀███ ███  ███  ███   ███▄▄███   ███  ███  ▀████ ███▀▀▀███ ███▀▀███    ███  ▀████ ███▄▄███ ███  ▀▀  ███ ███      ███▀▀██▄  ███▄▄▄███    ▄███▄▄▄   ███▄▄███ 
███  ███ ██████▀  ▄███▄   ▀████▀   ▄███▄ ███    ███ ███   ███ ███  ███    ███    ███ ▀██████▀ ███      ███ ▀███████ ███  ▀███  ▀█████▀    ████████ ██ ▀████▀  
                                            \033[31mPensei em um número entre 0 à 100, tente adivinhá-lo\033[m """)
    computador = random.randint(0,100)
    vidas = 5
    if vidas > 0:
        print('Vidas:','❤ '*vidas)
    while True:
        numh = int(input('Digite o número: '))
        if computador == numh:
            print('\033[33mParabéns! Você acertou.\033[m')
            print(f'Vidas:','❤ '*vidas)
            break
        else:
            print('\nNão foi dessa vez.')
            vidas -= 1
            if vidas > 0:
                print(f'\nVidas:','❤ '*vidas)
            if computador < numh:
                print('O número que eu pensei é menor que seu número!')
            else:
                print('O número que eu pensei é maior que seu número!')
        if vidas == 0:
            print('Vidas: 🖤🖤🖤')
            print(f'\nVocê perdeu. O número era: {computador}')
            break

if __name__ == "__main__":
    super_adivinha()
