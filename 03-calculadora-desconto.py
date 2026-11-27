import os
os.system("cls")

print("Calculadora de Desconto")

#Passo 1 - Entrada de Dados

Produto = input("Informe o Produto:")
Valor = int(input("Informe o valor:"))
Reducao = int(input("Informe a redução:"))



#Passo 2 - Processamento                                                                                                                                                      
Desconto = Valor * Reducao / 100

#Passo 3 - Saída

print("---------")
print(f"Olá seu {Produto}, atingiu o desconto no valor de: {Desconto}")

input("Pressione Enter para finalizar")
