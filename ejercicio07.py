import time
import random
import threading
import asyncio
import multiprocessing

def consulta_bd(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre}: consultando... ({tiempo}s)")
    time.sleep(tiempo)
    print(f"{nombre}: consulta finalizada")

def usando_hilos():
    print("\n")
    print("CONCURRENCIA CON HILOS ")
    print()

    inicio = time.time()

    hilos = []
    for i in range(3):
        hilo = threading.Thread(
            target=consulta_bd,
            args=(f"Consulta {i+1}",)
        )
        hilos.append(hilo)
        hilo.start()

    for hilo in hilos:
        hilo.join()

    fin = time.time()
    print(f"Tiempo total (hilos): {fin - inicio:.2f} segundos")

async def consulta_async(nombre):
    tiempo = random.randint(1, 5)
    print(f"{nombre}: consultando... ({tiempo}s)")
    await asyncio.sleep(tiempo)
    print(f"{nombre}: consulta finalizada")


async def usando_asyncio():
    print("\n")
    print("CONCURRENCIA ASÍNCRONA ")
    print()

    inicio = time.time()

    tareas = [
        consulta_async("Consulta 1"),
        consulta_async("Consulta 2"),
        consulta_async("Consulta 3")
    ]

    await asyncio.gather(*tareas)

    fin = time.time()
    print(f"Tiempo total (asyncio): {fin - inicio:.2f} segundos")

def usando_procesos():
    print()
    print("CONCURRENCIA CON PROCESOS ")
    print()

    inicio = time.time()

    procesos = []
    for i in range(3):
        proceso = multiprocessing.Process(
            target=consulta_bd,
            args=(f"Consulta {i+1}",)
        )
        procesos.append(proceso)
        proceso.start()

    for proceso in procesos:
        proceso.join()

    fin = time.time()
    print(f"Tiempo total (procesos): {fin - inicio:.2f} segundos")

if __name__ == "__main__":
    usando_hilos()
    asyncio.run(usando_asyncio())
    usando_procesos()
