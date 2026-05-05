#fonte: Coder Mini
#patorjk
while True:
    print("""\033[31m
                                                                            
     ▄▄▄   ▄▄▄▄▄    ▄▄▄▄▄▄▄    ▄▄▄▄▄   ▄▄▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄  ▄▄▄▄▄▄▄   ▄▄▄▄   
     ███ ▄███████▄ ███▀▀▀▀▀  ▄███████▄ ▀▀▀███▀▀▀ ███▀▀▀▀▀ ███▀▀▀▀▀ ▄██▀▀██▄ 
     ███ ███   ███ ███       ███   ███    ███    ███▄▄    ███      ███  ███ 
▄▄▄  ███ ███▄▄▄███ ███  ███▀ ███▄▄▄███    ███    ███      ███      ███▀▀███ 
 ▀████▀   ▀█████▀  ▀██████▀   ▀█████▀     ███    ▀███████ ▀███████ ███  ███ 
                        \033[1;31mDesenvolvido por: Samuel\033[35m

\033[32m[ 1 ]\033[35m - \033[35mMad Libs
\033[32m[ 2 ]\033[35m - \033[35mAdivinha número
\033[32m[ 3 ]\033[35m - \033[35mPar ou Ímpar
\033[32m[ 4 ]\033[35m - \033[35mJokenpô
\033[32m[ 5 ]\033[35m - \033[35mCara ou Coroa
\033[32m[ 6 ]\033[35m - \033[35mSuper adivinha número

      

\033[32m[ 0 ]\033[35m - \033[35mSair\033[m""")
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
    else:
        print('Escolha entre 1 à 6!')
