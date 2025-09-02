import asyncio
import flet as ft
from pulsectl_asyncio import PulseAsync

async def get_volume():
    async with PulseAsync("volume-control") as pulse:
        sinks = await pulse.sink_list()
        if not sinks:
            return None, 0

        sink = sinks[0]
        vol = sink.volume.value_flat
        return sink, int(vol * 100)


async def set_volume(sink,value):
    async with PulseAsync("volume-control") as pulse:
        vol = value / 100.0
        await pulse.volume_set_all_chans(sink, vol)


def volume_level():
    # ⚡ Resolver corrutina aquí (bloqueante solo en la creación del tab)
    sink, porcentaje = asyncio.run(get_volume())

    volumen_texto = ft.Text(f"Volume level: {porcentaje}%")
    volumen_icon = ft.Icon(ft.Icons.VOLUME_UP)

    # Slider para controlar el volumen
    def volume_change(e):
        print("Volume changed")
        new_val = int(e.control.value)
        volumen_texto.value = f"Volume level: {new_val}%"
        volumen_texto.update()

        # Cambiar ícono según el nivel
        if new_val == 0:
            volumen_icon.name = ft.Icons.VOLUME_OFF
        elif new_val < 40:
            volumen_icon.name = ft.Icons.VOLUME_MUTE
        elif new_val < 80:
            volumen_icon.name = ft.Icons.VOLUME_DOWN
        else:
            volumen_icon.name = ft.Icons.VOLUME_UP

    
        volumen_icon.update()
        # Actualizar volumen en background
        asyncio.run(set_volume(sink,new_val))

    slider = ft.Slider(
        min=0, 
        max=100, 
        value=porcentaje,
        divisions=100, 
        label="{value}%",
        on_change=volume_change
    )

    return ft.Column(
        controls=[
            ft.Row([volumen_icon, volumen_texto]),
            slider
        ],
        alignment="center",
        horizontal_alignment="center"
    )

