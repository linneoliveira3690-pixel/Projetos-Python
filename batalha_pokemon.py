import os
os.system ("cls")

print("Escolha seu Pokemon:")
print("1 - Pikachu")
print("2 - Chapikur")
print("3 - Jolteon")
 
escolha = int(input("Digite 1, 2 ou 3: "))
 
if escolha == 1:
    pokemon = "Pikachu"
    vida = 100
    dano = 20
elif escolha == 2:
    pokemon = "Chapikur"
    vida = 100
    dano = 25
elif escolha == 3:
    pokemon = "Jolteon"
    vida = 100
    dano = 15
else:
    pokemon = "Pikachu"
    vida= 100
    dano = 20
 
inimigo = "Jolteon"
if pokemon == "Jolteon":
    inimigo = "Pikachu"
 
vida_inimigo = 100
dano_inimigo = 18
 
print("Você escolheu " + pokemon + " contra " + inimigo + "!")
 
while vida > 0 and vida_inimigo > 0:
    print("Suas vidas:", vida, "| Vida inimigo:", vida_inimigo)
    ataque = int(input("Digite 1 para atacar: "))
 
    if ataque == 1:
        vida_inimigo = vida_inimigo - dano
        print(pokemon + " atacou e tirou", dano, "de vida!")
    else:
        print("Opção inválida! Você perdeu a batalha.")
 
    if vida_inimigo > 0:
        vida = vida - dano_inimigo
        print(inimigo + " atacou e tirou", dano_inimigo, "de vida!")
 
if vida > 0:
    print("Você venceu!")
else:
    print("Você perdeu!")


