import requests
import pandas as pd


URL = "https://api.open-meteo.com/v1/forecast?latitude=55.75&longitude=37.61&current_weather=true"


def extract_data():
    """Отправляет запрос к API и возвращает данные в формате JSON."""
    print('Extracting data...')
    
    try:
        response = requests.get(URL)
        # Проверяем, что сервер ответил "ОК" (код 200). 
        # Если будет ошибка (например, 404), программа сообщит об этом.
        response.raise_for_status()
        
        row_data = response.json()
        print('Data extracted successfully!')
        return row_data
        
    except requests.exceptions.RequestException as e:
        print(f"Error during extraction: {e}")
        return None
    
def transform_data(row_data):
    current_info = row_data['current_weather']
    df = pd.DataFrame([current_info])
    return df


def load_data(df):
    df.to_csv('weather_data.csv', index=False)
    print("Data saved to weather_data.csv")



if __name__ == "__main__":
    weather_data = extract_data()

    if weather_data:
        df = transform_data(weather_data)
        print(df)

        # сохраняем готовую таблицу в файл
        load_data(df)



