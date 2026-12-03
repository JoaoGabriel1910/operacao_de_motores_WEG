import json
import os
from datetime import datetime


ARQUIVO = "entregas_weg.json"




def carregar_entregas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r", encoding="utf-8") as arquivo:
            return json.load(arquivo)
    return []




def salvar_entregas(entregas):
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(entregas, arquivo, indent=4, ensure_ascii=False)




def cadastrar_entrega(entregas):
    print("\n===== CADASTRO DE ENTREGA WEG =====")


    motor = {
        "codigo": len(entregas) + 1,
        "modelo": input("Modelo do motor: "),
        "potencia": input("Potência (CV): "),
        "serie": input("Número de série: "),
        "cliente": input("Nome do cliente: "),
        "endereco": input("Endereço de entrega: "),
        "data": datetime.now().strftime("%d/%m/%Y"),
        "status": "Pendente"
    }


    entregas.append(motor)
    salvar_entregas(entregas)


    print("\nEntrega cadastrada com sucesso!")




def consultar_entregas(entregas):
    print("\n===== ENTREGAS CADASTRADAS =====")


    if not entregas:
        print("Nenhuma entrega cadastrada.")
        return


    for motor in entregas:
        print("-" * 40)
        print(f"Código: {motor['codigo']}")
        print(f"Modelo: {motor['modelo']}")
        print(f"Potência: {motor['potencia']} CV")
        print(f"Série: {motor['serie']}")
        print(f"Cliente: {motor['cliente']}")
        print(f"Endereço: {motor['endereco']}")
        print(f"Data: {motor['data']}")
        print(f"Status: {motor['status']}")




def concluir_entrega(entregas):
    consultar_entregas(entregas)


    if not entregas:
        return


    try:
        codigo = int(input("\nDigite o código da entrega: "))


        for motor in entregas:
            if motor["codigo"] == codigo:
                motor["status"] = "Concluída"
                salvar_entregas(entregas)
                print("\nEntrega concluída com sucesso!")
                return


        print("Código não encontrado.")


    except ValueError:
        print("Digite um código numérico válido.")




def menu():
    entregas = carregar_entregas()


    while True:
        print("\n================================")
        print("    CONTROLE DE ENTREGA WEG")
        print("================================")
        print("1 - Cadastrar entrega")
        print("2 - Consultar entregas")
        print("3 - Concluir entrega")
        print("0 - Sair")
        print("================================")


        opcao = input("Escolha uma opção: ")


        if opcao == "1":
            cadastrar_entrega(entregas)


        elif opcao == "2":
            consultar_entregas(entregas)


        elif opcao == "3":
            concluir_entrega(entregas)


        elif opcao == "0":
            print("Sistema encerrado!")
            break


        else:
            print("Opção inválida!")




menu()