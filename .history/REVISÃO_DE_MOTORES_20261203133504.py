import datetime

class RevisaoMotorWEG:
    def __init__(self, tag, modelo, potencia_cv, rpm, tensao_v, horas_operacao):
        self.tag = tag
        self.modelo = modelo  # Ex: W22 IR3 Premium
        self.potencia_cv = potencia_cv
        self.rpm = rpm
        self.tensao_v = tensao_v
        self.horas_operacao = horas_operacao
        self.data_revisao = datetime.date.today().strftime("%d/%m/%Y")
        self.checklist = {}
        self.observacoes = []

    def avaliar_isolamento(self, resistencia_mohm, temperatura_c):
        """
        Avalia a resistência de isolamento (Megômetro) corrigida para 40°C,
        conforme norma IEEE 43 / Manual WEG.
        """
        # Fator de correção aproximado (dobra a cada 10°C de diferença)
        fator_kt = 0.5 ** ((40 - temperatura_c) / 10)
        r_40c = resistencia_mohm * fator_kt

        # Critério geral WEG para baixa tensão (< 1000V): mínimo recomendado > 100 MOhm
        if r_40c >= 100:
            status = "APROVADO (Excelente)"
        elif 5 <= r_40c < 100:
            status = "ALERTA (Atenção / Monitorar secagem)"
        else:
            status = "REPROVADO (Crítico - Risco de queima, necessita secagem/rebobinagem)"

        self.checklist["Isolamento (40°C)"] = f"{r_40c:.2f} MΩ -> {status}"

    def avaliar_corrente(self, r, s, t, corrente_nominal):
        """Verifica o desbalanceamento de corrente entre as fases."""
        media = (r + s + t) / 3
        max_desvio = max(abs(r - media), abs(s - media), abs(t - media))
        desbalanceamento_pct = (max_desvio / media) * 100 if media > 0 else 0

        sobrecarga = any(fase > corrente_nominal * 1.05 for fase in [r, s, t])

        if desbalanceamento_pct > 5 or sobrecarga:
            status = f"ALERTA (Desbalanceamento: {desbalanceamento_pct:.1f}% | Nominal: {corrente_nominal}A)"
        else:
            status = f"APROVADO (Desbalanceamento: {desbalanceamento_pct:.1f}%)"

        self.checklist["Correntes (R/S/T)"] = f"{r}A / {s}A / {t}A -> {status}"

    def avaliar_mecanica_e_lubrificacao(self, vibracao_mms, temp_mancal_c, relubrificado):
        """
        Avalia vibração global (ISO 10816 / 20816) e temperatura de mancais.
        """
        # Limite típico de alerta para motores industriais de médio porte: 4.5 mm/s
        status_vib = "APROVADO" if vibracao_mms <= 4.5 else "ALERTA (Vibração excessiva)"
        # Temperatura típica limite em mancais: ~80°C a 90°C dependendo da graxa (ex: Polyrex EM)
        status_temp = "APROVADO" if temp_mancal_c <= 85 else "ALERTA (Superaquecimento no mancal)"
        status_lub = "Realizada" if relubrificado else "Não necessária / Pendente"

        self.checklist["Vibração"] = f"{vibracao_mms} mm/s -> {status_vib}"
        self.checklist["Temp. Mancais"] = f"{temp_mancal_c}°C -> {status_temp}"
        self.checklist["Lubrificação"] = status_lub

    def inspecao_visual(self, limpeza_ok, ventilacao_ok, caixa_ligacao_ok):
        self.checklist["Limpeza Carcaça/Aletas"] = "OK" if limpeza_ok else "PENDENTE (Limpar obstruções)"
        self.checklist["Ventoinha/Defletora"] = "OK" if ventilacao_ok else "AVARIADA (Substituir)"
        self.checklist["Caixa de Ligação/Aterramento"] = "OK" if caixa_ligacao_ok else "REAPERTO NECESSÁRIO"

    def adicionar_observacao(self, texto):
        self.observacoes.append(texto)

    def gerar_relatorio(self):
        print("=" * 60)
        print(f"RELATÓRIO DE REVISÃO DE MOTOR ELÉTRICO - WEG")
        print("=" * 60)
        print(f"Data: {self.data_revisao} | TAG: {self.tag}")
        print(f"Modelo: {self.modelo} | Potência: {self.potencia_cv} CV | {self.rpm} RPM | {self.tensao_v}V")
        print(f"Horímetro: {self.horas_operacao} h")
        print("-" * 60)
        print("RESULTADOS DAS INSPEÇÕES:")
        for item, resultado in self.checklist.items():
            print(f" • {item}: {resultado}")
        
        if self.observacoes:
            print("-" * 60)
            print("OBSERVAÇÕES TÉCNICAS:")
            for obs in self.observacoes:
                print(f" - {obs}")
        print("=" * 60)


# --- Exemplo de Uso Prático ---
if __name__ == "__main__":
    # 1. Cadastrar dados da placa do motor WEG
    motor_bomba_01 = RevisaoMotorWEG(
        tag="MTR-014",
        modelo="WEG W22 IR3 Premium - Carcaça 160M",
        potencia_cv=20,
        rpm=1760,
        tensao_v=380,
        horas_operacao=12450
    )

    # 2. Inserir medições coletadas em campo
    motor_bomba_01.avaliar_isolamento(resistencia_mohm=450, temperatura_c=28)
    motor_bomba_01.avaliar_corrente(r=28.5, s=29.0, t=28.2, corrente_nominal=29.5)
    motor_bomba_01.avaliar_mecanica_e_lubrificacao(vibracao_mms=2.1, temp_mancal_c=62, relubrificado=True)
    motor_bomba_01.inspecao_visual(limpeza_ok=True, ventilacao_ok=True, caixa_ligacao_ok=True)

    # 3. Adicionar notas do técnico
    motor_bomba_01.adicionar_observacao("Utilizada graxa Mobil Polyrex EM conforme placa de identificação.")
    motor_bomba_01.adicionar_observacao("Reaperto dos bornes realizado com torquímetro.")

    # 4. Exibir o laudo técnico
    motor_bomba_01.gerar_relatorio()
