import flet as ft
import asyncio
from datetime import datetime
from volume_level import volume_level
from settings import day_names, month_names,api_key, lat, lon, lang
from weather import weather_info,execute_tasks

month_names = month_names
day_names = day_names
api_key = api_key
lat = lat
lon = lon
lang = lang

###################      MAIN                ###################
def main(page: ft.Page):
    page.bgcolor = ft.Colors.BLACK
    page.title = "Pi Radio Clock"
    page.window.title_bar_hidden = True
    page.window.width = 800
    page.window.height = 480    
    page.update()  



    ############   Reloj_screen  #######################################
    # Obtener la hora actual
    time = ft.Text(color="green", size=80)
    time_second = ft.Text(color="green", size=20)
    date = ft.Text(color="blue", size=50)

    #weather_screen
    color_weather_font = "#51439a"
    weather_temp = ft.Text(size=40,color=color_weather_font)
    weather_hum = ft.Text(size=40,color=color_weather_font)
    weather_wind = ft.Text( size=30,color=color_weather_font)
    weather_descrip = ft.Text( size=30,color=color_weather_font)

    weather_column = ft.Column([
        ft.Row([time,time_second], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([date], alignment=ft.MainAxisAlignment.CENTER),
        ft.Row([weather_temp, weather_hum], alignment=ft.MainAxisAlignment.CENTER, spacing=100),
        ft.Row([weather_wind, weather_descrip], alignment=ft.MainAxisAlignment.CENTER, spacing=100)
    ])
    ############   Tabs  #######################################

    tabs = ft.Tabs(
        selected_index=0,
        animation_duration=300,
        tabs=[

            ft.Tab(text="Reloj",icon=ft.Icons.WATCH_LATER,content=weather_column), 
            ft.Tab(text="Radio",icon=ft.Icons.RADIO),
            ft.Tab(text="Reproductor",icon=ft.Icons.PLAY_CIRCLE_OUTLINE_OUTLINED),
            ft.Tab(text="Alarma",icon=ft.Icons.ACCESS_ALARM),
            ft.Tab(text="Volumen",icon=ft.Icons.VOLUME_UP,content=volume_level()),
            ft.Tab(text="Configuracion",icon=ft.Icons.SETTINGS)
        ],
        expand=True
    )
    page.add(tabs)

    ################ Reloj update ###################

    async def update_clock():
        last_minute = ""
        text_weather = ""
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
            time_second.value = second
            time_second.update()

            time.value = f"{hour}:{minute} {meridiem}"
            time.update()
            date.value = f"{day_name}  {day}  {month_name}"
            date.update()

            if int(second) == 30:
                    text_weather = update_weather()
            if minute != last_minute and int(minute)%1==0:  # Cada minuto     
                asyncio.create_task(asyncio.to_thread(execute_tasks, int(hour), int(minute), meridiem, text_weather))
            last_minute = minute
            await asyncio.sleep(1)
    page.run_task(update_clock)

    def update_weather():
        weather_t, weather_d, weather_h, weather_w, weather_text = weather_info()

        weather_temp.value = f'Temp: {weather_t}°C'
        weather_hum.value = f'Hum: {weather_h}%'
        weather_wind.value = f'Viento: {weather_w} km/h'
        weather_descrip.value = weather_d.capitalize()
        weather_temp.update()
        weather_hum.update()
        weather_wind.update()
        weather_descrip.update()
        return weather_text
    
ft.app(target=main)


