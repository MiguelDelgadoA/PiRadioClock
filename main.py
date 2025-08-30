import flet as ft
import asyncio
from datetime import datetime
from audio import audio_gtts
from weather import weather_info
from settings import month_names, day_names

month_names = month_names
day_names = day_names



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

def test():
    print('test')


    

def execute_tasks(hour, minute, meridiem):
    audio_clock(hour, minute, meridiem)
    audio_gtts(weather_info()[4])
    test()

def main(page: ft.Page):
    page.bgcolor = ft.Colors.BLACK
    page.title = "Pi Radio Clock"
    page.window.title_bar_hidden = True

    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.window.width = 800
    page.window.height = 480
    #page.window.resizable = True  # evita que el usuario cambie tamaño
    page.update() 



    ##Reloj_screen
    # Obtener la hora actual
    time = ft.Text(color="green", size=80)
    date = ft.Text(color="blue", size=50)

    #weather_screen
    color_weather_font = "#51439a"
    weather_temp = ft.Text(size=40,color=color_weather_font)
    weather_hum = ft.Text(size=40,color=color_weather_font)
    weather_wind = ft.Text( size=30,color=color_weather_font)
    weather_descrip = ft.Text( size=30,color=color_weather_font)

    weather_column = ft.Column([
        ft.Row([weather_temp, weather_hum], alignment=ft.MainAxisAlignment.CENTER, spacing=100),
        ft.Row([weather_wind, weather_descrip], alignment=ft.MainAxisAlignment.CENTER, spacing=100)
    ])
    page.add(time, date, weather_column)


    async def update_clock():
        last_minute = ""
        while True:
            now = datetime.now()
            day_name = day_names[now.weekday()]
            hour_24 = now.strftime("%H")
            minute = now.strftime("%M")
            second = now.strftime("%S")
            day = now.strftime("%d")
            month_name = month_names[int(now.strftime("%m")) - 1]
            meridiem = now.strftime("%p")

            hour = hour_24 if int(hour_24) < 13 else int(hour_24) - 12

            time.value = f"{hour}:{minute} {meridiem}"
            time.update()
            date.value = f"{day_name}  {day}  {month_name}"
            date.update()

            
            

            print(minute, second)
            if minute != last_minute and int(minute)%10==0:# and (minute == "00" or minute == "30"):
                print('hello ')
                asyncio.create_task(asyncio.to_thread(execute_tasks, int(hour), int(minute), meridiem))
            last_minute = minute
            await asyncio.sleep(1)

    async def update_wather():
        while True:

            weather_t, weather_d, weather_h, weather_w, weather_text = weather_info()

            weather_temp.value = f'Temp: {weather_t}°C'
            weather_hum.value = f'Hum: {weather_h}%'
            weather_wind.value = f'Viento: {weather_w} km/h'
            weather_descrip.value = weather_d.capitalize()

            weather_temp.update()
            weather_hum.update()
            weather_wind.update()
            weather_descrip.update()
            await asyncio.sleep(60)
    
   



    page.run_task(update_clock)
    page.run_task(update_wather)

ft.app(target=main)


