import os
os.system("cls")

#Lista inicial
nomes = ["Joaquim", "Maria", "Ana"]
print("Listas inicial:", nomes)

#Adicionando elementos
nomes.append("Carlos") # Adicionar ao final
print("Após append:", nomes)

nomes.insert(1, "Fernanda")
print("Apos insert:", nomes) # Insere "Fernanda" na posição 1

# Modificando elementos
nomes[2] = "Paulo" # Modificando o elemento no índice 2
print("Após modificação:", nomes)

del nomes[1]
print("Após del:", nomes)

nomes.append("Maria") #adicionar valor no último indice
print("Após append:", nomes)

#nomes.remove("Maria")
#print("Após remove:", nomes)

removido = nomes.pop(2)
print(f"Após pop(removido '{removido}:", nomes)

print(nomes[0])
print(nomes[1])
print(nomes[2])

nomes[0]= "João"

print(nomes[0])
print(nomes[1])
print(nomes[2])

