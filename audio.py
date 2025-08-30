#pip install gTTS 
#pip install pygame

import io
import pygame
from gtts import gTTS

#Tener el audio de gTTS temporalmente en memoria
def audio_gtts(texto):
    try:
        # Configurar el texto y el idioma
        idioma = "es"

        # Crear el audio en memoria
        audio = gTTS(text=texto, lang=idioma)
        audio_file = io.BytesIO()
        audio.write_to_fp(audio_file)
        audio_file.seek(0)  # Rebobinar al inicio del archivo en memoria
        reproducir_audio(audio_file)
    except Exception as e:
        print(f"Error con gTTS: {e}")
        reproducir_audio('./audio_error_conexion.mp3')
        

def reproducir_audio(audio):
        # Reproducir el audio con pygame
        audio_file=audio
        pygame.mixer.init()
        pygame.mixer.music.load(audio_file, "mp3")
        pygame.mixer.music.play()

        # Mantener el programa abierto mientras el audio se reproduce
        while pygame.mixer.music.get_busy():
            pass

        print("Reproducción terminada.")


