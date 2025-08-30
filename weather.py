#pip install requests
#pip install mysql-connector-python

import requests
from audio import audio_gtts
from settings import api_key, lat, lon, lang
api_key = api_key
lat = lat
lon = lon
lang = lang

def weather_info():


    # URL de la API para obtener el clima en formato JSON
    url = f"https://api.openweathermap.org/data/2.5/weather?lat={lat}&lon={lon}&appid={api_key}&lang={lang}"
    
    # Realizar la solicitud HTTP
    respuesta = requests.get(url)
       
    if respuesta.status_code == 200:  # Si la solicitud es exitosa
        datos = respuesta.json()   
        # Extraer información relevante
        print(datos)
        temp = round(float(datos['main']['temp'])-273.15, 1)
        descrip = datos['weather'][0]['description']
        hum = datos['main']['humidity']
        wind = round(float(datos['wind']['speed'])*3600/1000, 1)

        text = f'La temperatura actual es de: {temp}°C, con {descrip}, la humedad relativa es de {hum}% y la velocidad del viento es {wind} km/h)'
    else:
        text = f"Error: {respuesta.status_code}. No se pudo obtener el clima."

    print(text)   
    return temp, descrip, hum, wind,text




