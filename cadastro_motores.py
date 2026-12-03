import sqlite3

def conectar_banco():
    conn = sqlite3.connect('motores_weg.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS motores (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            numero_serie TEXT UNIQUE NOT NULL,
            linha TEXT NOT NULL,
            potencia_cv REAL NOT NULL,
            polos INTEGER NOT NULL,
            tensao TEXT NOT NULL,
            carcaca TEXT NOT NULL,
            grau_protecao TEXT NOT NULL,
            status TEXT DEFAULT 'Em operação'
        )
    ''')
    conn.commit()
    return conn

def registrar_motor():
    print("\n--- NOVO REGISTRO DE MOTOR WEG ---")
    numero_serie = input("Número de Série (ex: 1045892310): ").strip()
    linha = input("Linha (ex: W22, W21, W50, W60): ").strip().upper()
    
    try:
        potencia_cv = float(input("Potência em CV (ex: 5.0): "))
        polos = int(input("Número de Polos (ex: 2, 4, 6, 8): "))
    except ValueError:
        print("Erro: Potência deve ser número decimal e Polos deve ser inteiro.")
        return

    tensao = input("Tensão Nominal (ex: 220/380V): ").strip()
    carcaca = input("Carcaça IEC (ex: 112M, 132S): ").strip().upper()
    grau_protecao = input("Grau de Proteção (ex: IP55, IP66): ").strip().upper()

    conn = conectar_banco()
    cursor = conn.cursor()

    try:
        cursor.execute('''
            INSERT INTO motores (numero_serie, linha, potencia_cv, polos, tensao, carcaca, grau_protecao)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (numero_serie, linha, potencia_cv, polos, tensao, carcaca, grau_protecao))
        conn.commit()
        print(f"\nSucesso: Motor série {numero_serie} registrado!")
    except sqlite3.IntegrityError:
        print("\nErro: Já existe um motor cadastrado com este Número de Série.")
    finally:
        conn.close()

def listar_motores():
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM motores')
    motores = cursor.fetchall()
    conn.close()

    print("\n--- MOTORES WEG REGISTRADOS ---")
    if not motores:
        print("Nenhum motor cadastrado no momento.")
        return

    for m in motores:
        print(f"ID: {m[0]} | Série: {m[1]} | Linha: {m[2]} | {m[3]} CV | {m[4]} Polos | {m[5]} | Carcaça: {m[6]} | {m[7]} | Status: {m[8]}")

def buscar_motor():
    serie = input("\nDigite o Número de Série para busca: ").strip()
    conn = conectar_banco()
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM motores WHERE numero_serie = ?', (serie,))
    motor = cursor.fetchone()
    conn.close()

    if motor:
        print("\n--- DETALHES DO MOTOR ---")
        print(f"ID: {motor[0]}")
        print(f"Número de Série: {motor[1]}")
        print(f"Linha: {motor[2]}")
        print(f"Potência: {motor[3]} CV")
        print(f"Polos: {motor[4]}")
        print(f"Tensão: {motor[5]}")
        print(f"Carcaça: {motor[6]}")
        print(f"Grau de Proteção: {motor[7]}")
        print(f"Status: {motor[8]}")
    else:
        print("\nMotor não encontrado.")

def menu():
    while True:
        print("\n=== CONTROLE DE MOTORES WEG ===")
        print("1. Registrar novo motor")
        print("2. Listar todos os motores")
        print("3. Buscar por número de série")
        print("4. Sair")
        
        opcao = input("Escolha uma opção: ")

        if opcao == '1':
            registrar_motor()
        elif opcao == '2':
            listar_motores()
        elif opcao == '3':
            buscar_motor()
        elif opcao == '4':
            print("Encerrando o sistema...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == '__main__':
    menu()
