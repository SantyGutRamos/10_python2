import time
import random
import threading
import asyncio
import multiprocessing as mp

NUM_URLS = 50
urls = [f"http://fakeurl.com/{i}" for i in range(NUM_URLS)]

def descargar(url):
    tiempo_espera = random.uniform(0.5, 2.0)
    time.sleep(tiempo_espera)
    return f"OK: {url}"

async def descargar_async(url):
    tiempo_espera = random.uniform(0.5, 2.0)
    await asyncio.sleep(tiempo_espera)
    return f"OK: {url}"

def medir_tiempo(func, *args, **kwargs):
    inicio = time.time()
    resultado = func(*args, **kwargs)
    fin = time.time()
    tiempo_total = fin - inicio
    return tiempo_total, resultado

print("Ejecución Secuencial...")
tiempo_secuencial, _ = medir_tiempo(lambda: [descargar(url) for url in urls])

print("Ejecución con Multihilo (threading)...")
def ejecutar_threading():
    resultados = []
    hilos = []
    
    def hilo_descargar(url, lista_resultados):
        lista_resultados.append(descargar(url))

    for url in urls:
        h = threading.Thread(target=hilo_descargar, args=(url, resultados))
        hilos.append(h)
        h.start()

    for h in hilos:
        h.join()
    
    return resultados

tiempo_threading, _ = medir_tiempo(ejecutar_threading)

print("Ejecución con Asincronia (asyncio)...")
async def ejecutar_asyncio():
    tareas = [descargar_async(url) for url in urls]
    return await asyncio.gather(*tareas)

def wrapper_asyncio():
    return asyncio.run(ejecutar_asyncio())

tiempo_asyncio, _ = medir_tiempo(wrapper_asyncio)

print("Ejecucion con Multiprocesamiento (multiprocessing)...")
def ejecutar_multiprocessing():
    with mp.Pool() as pool:
        resultados = pool.map(descargar, urls)
    return resultados

tiempo_multiprocessing, _ = medir_tiempo(ejecutar_multiprocessing)

print("\nMedicion de tiempos")
tiempos = {
    "Secuencial": tiempo_secuencial,
    "Multihilo (threading)": tiempo_threading,
    "Asincronía (asyncio)": tiempo_asyncio,
    "Multiprocesamiento (multiprocessing)": tiempo_multiprocessing
}

mas_rapido = min(tiempos, key=tiempos.get)

print(f"Tiempo Secuencial:            {tiempo_secuencial:.2f} segundos")
print(f"Tiempo Multihilo (threading):  {tiempo_threading:.2f} segundos")
print(f"Tiempo Asincronía (asyncio):   {tiempo_asyncio:.2f} segundos")
print(f"Tiempo Multiprocesamiento:   {tiempo_multiprocessing:.2f} segundos")

print("\nresultados")
print(f"El enfoque más rápido fue: {mas_rapido}.")
