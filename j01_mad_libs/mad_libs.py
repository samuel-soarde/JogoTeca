def mad_libs():
    print("""\033[33m                      
▄▄▄      ▄▄▄   ▄▄▄▄   ▄▄▄▄▄▄     ▄▄▄      ▄▄▄▄▄ ▄▄▄▄▄▄▄    ▄▄▄▄▄▄▄ 
████▄  ▄████ ▄██▀▀██▄ ███▀▀██▄   ███       ███  ███▀▀███▄ █████▀▀▀ 
███▀████▀███ ███  ███ ███  ███   ███       ███  ███▄▄███▀  ▀████▄  
███  ▀▀  ███ ███▀▀███ ███  ███   ███       ███  ███  ███▄    ▀████ 
███      ███ ███  ███ ██████▀    ████████ ▄███▄ ████████▀ ███████▀ 
                    Sua história maluca\033[m""")
    verbo = input('Fale um verbo: ')
    animal = input('Fale um animal: ')
    adjetivo = input('Fale um adjetivo: ')
    objeto = input('Fale um objeto: ')
    lugar = input('Fale um lugar: ')
    emoção = input('Fale uma emoção: ')
    vilao = input('Digite alguém para ser um vilão: ')
    print(f"""  \033[32mEra uma vez, num local longínquo, um {adjetivo} {animal}, e em como estava sentindo {emoção} decidiu ir para o(a) {lugar}.
    Nesta grande viagem, ele encontrou algo totalmente inesperado, encontrou um(a) {objeto}.
    'O que faz aqui {adjetivo} {animal}?' - Disse o(a) {objeto}
    'Eu estava sentindo {emoção}, então decidi viajar para {lugar}'
    'Hm, para isso, você precisar {verbo} comigo antes' - respondeu prontamente o(a) {objeto}
    O(a) {adjetivo} {animal} se preparou rapidamente para {verbo} com o(a) {objeto}.
    
    Após ter {verbo} com o(a) {objeto} o {adjetivo} {animal} se despede agradecendo por o tempo que partilharam
    chegando no(a) {lugar}, {animal} finalmente se sente livre de {emoção} e fica por alguns momentos livre de seus pensamentos
    porém o(a) grande {vilao} chega 'HAHAHA {animal}, eu vim aqui para te derrotar!'
    o(a) {adjetivo} {animal} grita por ajuda, e de trás do(a) {vilao} o(a) {objeto} de antes aparece o nocauteando!
    'Obrigado {objeto}! Agora eu posso ficar mais calmo graças a você!' - Disse o {animal}
    'Não há necessidade de agradecer {adjetivo} {animal}, vamos {verbo} aqui enquanto esperamos a polícia prender o(a) {vilao}'
    E o {animal} e o {objeto} viveram felizes por 5 minutos até a polícia chegar.
    A polícia levou todos os três presos por pertubar a paz de todos no(a) {lugar}.
    """)
