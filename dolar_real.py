import os
os.system("Cls")

print("Conversão Dolar para o Real")

valor_dolar= float(input("Olá. Por favor, informe o valor em doláres que deseja converter"))
valor_cotacao = float(input("Por favor, informe qual é a cotação"))


valor_real = valor_dolar * valor_cotacao

print("---------")
print(f"O {valor_dolar}, convertido para {valor_real} é:")

input("Pressione Enter para finalizar...")

