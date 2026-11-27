import os
os.system ("Cls")

print ("Permitido para dirigir")

nome = input("Informe seu nome:")
ano_nascimento= int (input("Informe o ano de seu nascimento:"))
ano_atual = int (input("Informe o ano atual:"))
carteira = input("Possui carteira de motorista? 1-Sim / 0-Não")

idade = ano_atual - ano_nascimento

if idade>=18:
    print("Maior de Idade")
    if carteira == "1":
        print("Pode Dirigir")
    else:
        print("Não Pode Dirigir")
else:
    print("Menor de Idade.")

print("---------")
print(f"Nesse ano a idade é de:{idade}")


input("Pressione Enter para finalizar")
