def copiar_archivo_binario(origen, destino):
    try:
        with open(origen, "rb") as archivo_origen:
            with open(destino, "wb") as archivo_destino:
                while True:
                    bloque = archivo_origen.read(1024)
                    if not bloque:
                        break
                    archivo_destino.write(bloque)

        print("Archivo binario copiado correctamente.")

    except FileNotFoundError:
        print("Error: el archivo de origen no existe.")

    except Exception as e:
        print("Error inesperado:", e)


origen = input("Ingrese el archivo binario de origen: ")
destino = input("Ingrese el archivo binario de destino: ")

copiar_archivo_binario(origen, destino)
