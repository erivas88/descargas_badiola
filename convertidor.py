import os
from moviepy import VideoFileClip
import re

def extraer_audios():
    # Listamos los archivos en la carpeta actual
    archivos = [f for f in os.listdir('.') if f.endswith('.mp4')]
    archivos.sort() # Los ordenamos para procesarlos en secuencia

    print(f"--- Iniciando extracción de audio para {len(archivos)} archivos ---")

    for nombre_original in archivos:
        try:
            # Buscamos el número al final del nombre (ej: 26 de '...Audio_26.mp4')
            match = re.search(r'(\d+)\.mp4$', nombre_original)
            
            if match:
                numero = match.group(1)
                nombre_salida = f"Chapter_{numero}.mp3"
                
                print(f"\n[Procesando] {nombre_original} -> {nombre_salida}")
                
                # Proceso de extracción
                video = VideoFileClip(nombre_original)
                audio = video.audio
                
                # Escribimos el audio (bitrate de 192k es ideal para voz)
                audio.write_audiofile(nombre_salida, logger=None)
                
                # Cerramos los archivos para liberar memoria
                audio.close()
                video.close()
                
                print(f" > [OK] Guardado correctamente.")
            else:
                print(f"\n > [Saltado] No se encontró número en: {nombre_original}")

        except Exception as e:
            print(f" > [ERROR] Falló la conversión de {nombre_original}: {e}")

    print("\n--- ¡Proceso terminado! Todos los audios están listos ---")

if __name__ == "__main__":
    extraer_audios()