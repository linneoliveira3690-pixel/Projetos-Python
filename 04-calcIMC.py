import os
os.system("cls")

print  ("Calculo Do IMC")

#PASSO 1 : ENTRADA DE DADOS

nome = input("Informe seu nome: ")
idade = input ("Informe sua idade:")
peso = int(input("Informe seu peso:"))
altura = float(input("Informe sua altura:"))
 
#PASSO 2: PROCESSAMENTO
Imc = peso/ altura**2

#PASSO 3: SAÍDA


if Imc <=18.5:
    print("Abaixo do peso")
elif Imc <=24.9:
  print("Peso normal")
elif Imc <=29.9:
   print("Sobrepeso")
elif Imc<=34.9:
   print("Obesidade Grau I")  
elif Imc <=39.9:
   print("Obesidade Grau II")
else:
   Imc <= 40.0
   print("Obesidade grau III")

 












