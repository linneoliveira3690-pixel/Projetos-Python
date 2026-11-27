import os
os.system("Cls")

print ("Calculo da idade")

ano_nasc= int(input("Informe seu ano de nascimento"))
ano_atual= int(input("Informe o ano de atual"))

idade = ano_atual - ano_nasc  

print("---------")
print(f"A idade da pessoa nesse ano é de {idade}:")

input("Pressione Enter para finalizar")

