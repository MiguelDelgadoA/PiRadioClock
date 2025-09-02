from audio import audio_gtts
from datetime import datetime
import requests
from settings import api_key, lat, lon, lang, month_names, day_names


month_names = month_names
day_names = day_names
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

def audio_clock(hour, minute, meridiem):
    print('clock')
    if meridiem == "AM":
        leer = f" Buenos dias, la hora actual es: {hour} de la mañana y {minute} minutos "

    elif meridiem== "PM":
        if hour < 7 or hour == 12:
            leer = f" Buenas tardes, la hora actual es: {hour} de la tarde y {minute} minutos "
        else:
            leer = f" Buenas noches, la hora actual es: {hour} de la noche y {minute} minutos "
    audio_gtts(leer)

def execute_tasks(hour, minute, meridiem, text_weather):
    audio_clock(hour, minute, meridiem)
    if text_weather!="":
        audio_gtts(text_weather)



