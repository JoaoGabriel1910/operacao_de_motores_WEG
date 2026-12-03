print("=== RECEBIMENTO DE MOTOR WEG ===")


codigo = input("Código do motor: ")
modelo = input("Modelo do motor: ")
potencia = float(input("Potência do motor (CV): "))
peso = float(input("Peso do motor (kg): "))


print("\n=== INSPEÇÃO DO MOTOR ===")


embalagem = input("A embalagem está em boas condições? (sim/não): ")
motor = input("O motor apresenta danos? (sim/não): ")


print("\n=== RESULTADO DO RECEBIMENTO ===")


if embalagem.lower() == "sim" and motor.lower() == "não":
    print("Motor recebido com sucesso!")
    print("Status: APROVADO")
else:
    print("Motor recebido com irregularidades!")
    print("Status: REPROVADO")


print("\n=== DADOS DO MOTOR ===")
print("Código:", codigo)
print("Modelo:", modelo)
print("Potência:", potencia, "CV")
print("Peso:", peso, "kg")