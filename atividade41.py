# Validação de Login com While
# Permita que o usuário tente fazer login até digitar a senha correta ("1234").
# Mostre uma mensagem de erro a cada tentativa incorreta.

digitar_senha = int(input("Digite a Senha Correta: "))

while digitar_senha != 1234:
    print("Senha Incorreta!")
    tentativa = int(input("Digite sua Senha novamente: "))
    if tentativa == 1234:
        print("Acesso Permitido.")
        break
else:
    print("Senha Incorreta!")

if digitar_senha == 1234:
    print("Acesso Permitido..")
