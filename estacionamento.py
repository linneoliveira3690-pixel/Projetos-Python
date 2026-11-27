import os
os.system ("cls")
 
MAXIMO_VAGAS = 20
PRECO_HORA = 8.00
 
carro_estacionado = 0
faturamento = 0.0
 
def registro_entrada():
    global carro_estacionado
 
    id_placa = input("Placa do veículo: ")
 
    if carro_estacionado < MAXIMO_VAGAS:
        carro_estacionado += 1
        print(f"Veículo {id_placa} registrado com sucesso.")
        print(f"Veículos estacionados: {carro_estacionado}")
    else:
        print("Estacionamento sem vagas disponíveis")
 

def registro_saida():
    global carro_estacionado
    global faturamento
 
    if carro_estacionado == 0:
        print("No momento sem veículos estacionados.")
        return
 
    id_placa = input("Placa do veículo: ")
    quant_hora = float(input("Quantidade em horas estacionado: "))
 
    valor_pag = quant_hora * PRECO_HORA
 
    print(f"Veículo: {id_placa}")
    print(f"Taxa à pagar: R$ {valor_pag:.2f}")
 
    faturamento += valor_pag
    carro_estacionado -= 1
 
 
def consulta_vagas():
    vaga_disponivel = MAXIMO_VAGAS - carro_estacionado
 
    print("===== VAGAS DISPONÍVEIS =====")
    print(f"Veículos estacionados: {carro_estacionado}")
    print(f"Vagas disponíveis: {vaga_disponivel}")
    print(f"Capacidade total: {MAXIMO_VAGAS}")
 
 

def consulta_faturamento():
    print("===== FATURAMENTO =====")
    print(f"Valor de faturamento: R$ {faturamento:.2f}")
 

opcao = -1
 
while opcao != 0:
 
    print("\n===== SISTEMA DE ESTACIONAMENTO =====")
    print("1 - Registro de entrada do veículo")
    print("2 - Registro de saída do veículo")
    print("3 - Consulta de vagas disponíveis")
    print("4 - Consulta de faturamento")
    print("0 - Sair")
 
    opcao = int(input("Escolha uma opção: "))
 
    if opcao == 1:
        registro_entrada()
 
    elif opcao == 2:
        registro_saida()
 
    elif opcao == 3:
        consulta_vagas()
 
    elif opcao == 4:
        consulta_faturamento()
 
    elif opcao == 0:
        print("Sistema finalizado.")
 
    else:
        print("Sem sucesso por busca de informações. Por favor, faça uma nova tentativa.")