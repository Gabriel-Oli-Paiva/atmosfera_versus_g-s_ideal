import serial
import time
import csv
# Configura a conexão serial (ajuste a porta 'COM' e o baudrate)
arduino = serial.Serial('COM5', 9600, timeout=1)
time.sleep(2) # Aguarda a conexão estabilizar
# Variáveis ===============================================
dados_brutos = []
# Obtendo os dados ========================================
while True:
    for _ in range(10):
        linha = arduino.readline().decode('utf-8').rstrip()
        valores = [time.time(), *linha.split(",")]
        print(valores)
        dados_brutos.append(valores)
        time.sleep(0.1)
    with open('dados_brutos.csv', 'a', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerows(dados_brutos)  # Writes multiple rows at once
    dados_brutos = []
    time.sleep(1)