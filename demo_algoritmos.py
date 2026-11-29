"""Demostración de algoritmos.py con los productos reales y una medición de tiempos.

Ejecutar desde la carpeta del proyecto:   python demo_algoritmos.py
No modifica la base de datos (solo lee la tabla productos).
"""
import random
import time

from algoritmos import busqueda_binaria, ordenar_por_insercion
from database import GestorBaseDatos


def parte_1_productos_reales():
    print("=== 1) Productos reales: ordenar por nombre y buscar ===")
    with GestorBaseDatos().conectar() as conexion:
        productos = conexion.execute("SELECT codigo, nombre, precio_venta FROM productos").fetchall()
    por_nombre = lambda fila: fila[1].lower()
    ordenados = ordenar_por_insercion(productos, clave=por_nombre)
    for codigo, nombre, precio in ordenados:
        print(f"  {codigo:<5} {nombre:<32} S/ {precio:.2f}")
    for nombre in ("inca kola", "pizza"):
        pos = busqueda_binaria(ordenados, nombre, clave=por_nombre)
        print(f"  Buscar '{nombre}': " + (f"posición {pos} -> {ordenados[pos][1]}" if pos != -1 else "no está (-1)"))


def parte_2_tiempos():
    print("\n=== 2) Tiempos (por qué importa la complejidad) ===")
    azar = random.Random(1)
    datos = [azar.randint(0, 10**6) for _ in range(2000)]
    t = time.perf_counter(); ordenar_por_insercion(datos); t_ins = time.perf_counter() - t
    t = time.perf_counter(); sorted(datos); t_sorted = time.perf_counter() - t
    print(f"  Ordenar 2 000 números: inserción propia {t_ins*1000:.1f} ms | sorted() de Python {t_sorted*1000:.2f} ms")

    grande = sorted(azar.randint(0, 10**7) for _ in range(200_000))
    buscados = [azar.choice(grande) for _ in range(200)]
    t = time.perf_counter()
    for b in buscados:
        for i, v in enumerate(grande):        # búsqueda lineal escrita a mano
            if v == b:
                break
    t_lin = time.perf_counter() - t
    t = time.perf_counter()
    for b in buscados:
        busqueda_binaria(grande, b)
    t_bin = time.perf_counter() - t
    print(f"  200 búsquedas en 200 000 datos: lineal {t_lin*1000:.0f} ms | binaria {t_bin*1000:.2f} ms")
    print(f"  La binaria fue ~{t_lin / t_bin:,.0f} veces más rápida (pero exige lista ordenada).")


if __name__ == "__main__":
    parte_1_productos_reales()
    parte_2_tiempos()
