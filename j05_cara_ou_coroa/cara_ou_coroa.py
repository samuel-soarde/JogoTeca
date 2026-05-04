import random
def cara_coroa():
    moeda = random.choice(['cara','coroa','cara','coroa','cara','coroa','cara','coroa','cara','coroa','cara','coroa','coroa','coroa','coroa','coroa',])
    escolha = input('Escolha, cara ou coroa: ').lower()
    if escolha == moeda:
        if escolha == 'cara':
            print('Acertou! 🤠')
        else:
            print('Acertou! 👑')

    if escolha != moeda:
        if escolha == 'cara':
            print('Errou! Era 👑')
        else:
            print('Errou! Era 🤠')