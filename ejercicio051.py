def copiar_archivo_texto(origen, destino):
    try:
        with open(origen, "r", encoding="utf-8") as archivo_origen:
            with open(destino, "w", encoding="utf-8") as archivo_destino:
                for linea in archivo_origen:
                    archivo_destino.write(linea)

        print("Archivo de texto copiado correctamente.")

    except FileNotFoundError:
        print("El archivo de origen no existe.")

    except Exception as e:
        print("Error inesperado:", e)


origen = input("Ingrese el archivo de texto de origen: ")
destino = input("Ingrese el archivo de texto de destino: ")

copiar_archivo_texto(origen, destino)