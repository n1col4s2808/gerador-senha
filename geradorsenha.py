# módulo mais seguro que random para dados sensíveis como senhas
import secrets

import string

while True:
    caracteres = string.ascii_letters + string.digits + '!@#$%'
    senha = input('Qual tamanho da senha? ')

    try:
        senha_int = int(senha)
    except:
        print('Digite um tamanho válido')
        continue

# garante pelo menos um caractere de cada tipo obrigatório
    maiuscula = secrets.choice(string.ascii_uppercase)
    minuscula = secrets.choice(string.ascii_lowercase)
    numero = secrets.choice(string.digits)
    especial = secrets.choice('!@#$%')

    senha_gerada = maiuscula + minuscula + numero + especial

# desconta os 4 caracteres já adicionados acima
    if senha_int < 4:
        print('A senha precisa ter no mínimo 4 caracteres')
        continue

    for i in range(senha_int - 4):
        senha_gerada += secrets.choice(caracteres)

    print(f'Senha gerada: {senha_gerada}')

    opcao = input('Deseja escolher a senha? [S]im ou [N]ão: ').lower().strip()

    if opcao == 's':
        print('Senha gerada com sucesso!')
        break
    elif opcao == 'n':
        print('Gerando nova senha...')
        continue
    else:
        print('Escolha apenas S ou N')
        continue

