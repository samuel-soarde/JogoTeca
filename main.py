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
while True:
    print(f"""{cian}
                                                                            
     ▄▄▄   ▄▄▄▄▄    ▄▄▄▄▄▄▄    ▄▄▄▄▄   ▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄   ▄▄▄▄   
     ███ ▄███████▄ ███▀▀▀▀▀  ▄███████▄ ▀▀▀███▀▀▀ ███▀▀▀▀▀ ███▀▀▀▀▀ ▄██▀▀██▄ 
     ███ ███   ███ ███       ███   ███    ███    ███▄▄    ███      ███  ███ 
▄▄▄  ███ ███▄▄▄███ ███  ███▀ ███▄▄▄███    ███    ███      ███      ███▀▀███ 
 ▀████▀   ▀█████▀  ▀██████▀   ▀█████▀     ███    ▀███████ ▀███████ ███  ███ 
                        {verm}Desenvolvido por: Samuel

{verd}[ 1 ]{amar} - {rosa}Mad Libs
{verd}[ 2 ]{amar} - {rosa}Adivinha número
{verd}[ 3 ]{amar} - {rosa}Par ou Ímpar
{verd}[ 4 ]{amar} - {rosa}Jokenpô
{verd}[ 5 ]{amar} - {rosa}Cara ou Coroa
{verd}[ 6 ]{amar} - {rosa}Super adivinha número
{verd}[ 7 ]{amar} - {rosa}Genius

      

{verm}[ 0 ] - Sair{limp}""")
    escolha = input('Sua escolha: ')
    if escolha == '0':
        print('Até a próxima!')
        break
    elif escolha == '1':
        from j01_mad_libs.mad_libs import mad_libs 
        mad_libs() #testado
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
        super_adivinha()
    elif escolha == '6':
        from j06_adivinha_número_super.super_adivinha import super_adivinha
        super_adivinha()
    elif escolha == '7':
        from j07_genius.genius import genius
        genius()
        
    else:
        print('Escolha entre 1 à 6!')
