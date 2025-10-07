import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Definições do projeto
start_date = datetime(2025, 9, 29, 0, 0, 0)
end_date = start_date + timedelta(days=7)
interval = timedelta(minutes=15)

# Lista para armazenar os dados simulados
data_list = []
current_time = start_date

# Simulação para 7 dias, a cada 15 minutos
while current_time < end_date:
    # Sensor de Temperatura
    # Variação lógica: mais baixa à noite, mais alta durante o dia
    hour = current_time.hour
    if 6 <= hour <= 18:
        # Horário comercial
        temp = np.random.normal(23, 1)
    else:
        # Noite
        temp = np.random.normal(20, 1)

    # Sensor de Luminosidade (em lux)
    # Variação lógica: zero à noite, alta durante o dia
    if 7 <= hour <= 19:
        # Horário com luz natural/artificial
        luminosity = np.random.uniform(500, 1000)
    else:
        # Noite ou sem movimento
        luminosity = np.random.uniform(0, 50)

    # Sensor de Ocupação (booleano)
    # Variação lógica: maior ocupação em horário comercial
    is_weekend = current_time.weekday() >= 5
    if 8 <= hour <= 18 and not is_weekend:
        # Pico de ocupação em dias de semana
        occupation = 1 if np.random.rand() > 0.1 else 0
    else:
        # Fora do horário comercial ou fim de semana
        occupation = 1 if np.random.rand() > 0.9 else 0

    # Adicionar os dados à lista
    data_list.append([current_time, 'temperatura', temp])
    data_list.append([current_time, 'luminosidade', luminosity])
    data_list.append([current_time, 'ocupacao', occupation])

    current_time += interval

# Criar o DataFrame com os dados
df = pd.DataFrame(data_list, columns=['timestamp', 'sensor_id', 'valor_medido'])

# Salvar o DataFrame em um arquivo CSV
df.to_csv('smart_office_data.csv', index=False)

print("Arquivo 'smart_office_data.csv' criado com sucesso.")