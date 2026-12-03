def exibir_catalogo(catalogo):
    print("\n" + "="*45)
    print("   SISTEMA DE CONTROLE DE QUALIDADE - WEG")
    print("="*45)
    print("Selecione o modelo do motor para inspeção:\n")
    for codigo, dados in catalogo.items():
        print(f"[{codigo}] {dados['modelo']} ({dados['potencia']} - {dados['tensao']}V)")
    print("="*45)

def avaliar_motor(motor_escolhido):
    print(f"\n--- Iniciando Inspeção: {motor_escolhido['modelo']} ---")
    
    try:
        corrente = float(input(f"Corrente medida (Nominal: {motor_escolhido['corrente_nom']} A): "))
        temperatura = float(input(f"Temperatura da carcaça em °C (Máx: {motor_escolhido['temp_max']} °C): "))
        vibracao = float(input(f"Nível de vibração em mm/s (Máx: {motor_escolhido['vibracao_max']} mm/s): "))
        isolacao = float(input(f"Resistência de isolação em MΩ (Mín: {motor_escolhido['isolacao_min']} MΩ): "))
    except ValueError:
        print("\n[ERRO] Por favor, insira apenas valores numéricos (use ponto para decimais).")
        return

    falhas = []

    # 1. Verificação de Corrente (tolerância de +5% acima da nominal)
    limite_corrente = motor_escolhido['corrente_nom'] * 1.05
    if corrente > limite_corrente:
        falhas.append(f"Sobrecorrente detectada ({corrente}A > limite de {limite_corrente:.2f}A)")

    # 2. Verificação de Temperatura
    if temperatura > motor_escolhido['temp_max']:
        falhas.append(f"Superaquecimento ({temperatura}°C > máx {motor_escolhido['temp_max']}°C)")

    # 3. Verificação de Vibração (Norma ISO 10816)
    if vibracao > motor_escolhido['vibracao_max']:
        falhas.append(f"Vibração excessiva ({vibracao} mm/s > máx {motor_escolhido['vibracao_max']} mm/s)")

    # 4. Verificação de Isolação (Megômetro)
    if isolacao < motor_escolhido['isolacao_min']:
        falhas.append(f"Baixa resistência de isolação ({isolacao} MΩ < mín {motor_escolhido['isolacao_min']} MΩ)")

    # Relatório Final
    print("\n" + "-"*45)
    print("RESULTADO DA INSPEÇÃO DE QUALIDADE:")
    if not falhas:
        print(f"✅ APROVADO! O motor {motor_escolhido['modelo']} atende aos padrões.")
    else:
        print(f"❌ REPROVADO! Foram encontradas {len(falhas)} não conformidade(s):")
        for falha in falhas:
            print(f"   • {falha}")
    print("-"*45 + "\n")

def main():
    # Banco de dados com especificações baseadas em linhas reais da WEG
    catalogo_weg = {
        "1": {
            "modelo": "WEG W22 IR3 Premium",
            "potencia": "10 CV",
            "tensao": 380,
            "corrente_nom": 14.8,
            "temp_max": 80.0,      # Classe de isolação F/B
            "vibracao_max": 1.8,   # mm/s
            "isolacao_min": 100.0  # Megaohms
        },
        "2": {
            "modelo": "WEG W21 Alumínio",
            "potencia": "2 CV",
            "tensao": 220,
            "corrente_nom": 5.8,
            "temp_max": 75.0,
            "vibracao_max": 1.5,
            "isolacao_min": 100.0
        },
        "3": {
            "modelo": "WEG W50 Industrial",
            "potencia": "150 CV",
            "tensao": 440,
            "corrente_nom": 178.0,
            "temp_max": 90.0,
            "vibracao_max": 2.8,
            "isolacao_min": 200.0
        },
        "4": {
            "modelo": "WEG W22X à Prova de Explosão",
            "potencia": "25 CV",
            "tensao": 380,
            "corrente_nom": 35.5,
            "temp_max": 70.0,      # Restrição térmica mais rígida por segurança
            "vibracao_max": 1.8,
            "isolacao_min": 150.0
        }
    }

    while True:
        exibir_catalogo(catalogo_weg)
        escolha = input("Digite o número do motor desejado (ou 'S' para sair): ").strip().upper()

        if escolha == 'S':
            print("Encerrando o sistema...")
            break
        elif escolha in catalogo_weg:
            avaliar_motor(catalogo_weg[escolha])
        else:
            print("\n[AVISO] Opção inválida. Escolha um número da lista.")

if __name__ == "__main__":
    main()
