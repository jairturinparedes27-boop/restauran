"""Pruebas de algoritmos.py (no necesitan la interfaz ni la base de datos)."""
import random

import pytest

from algoritmos import busqueda_binaria, ordenar_por_insercion


# ---------- ordenar_por_insercion ----------
def test_ordena_numeros_desordenados():
    assert ordenar_por_insercion([5, 2, 9, 1, 5, 6]) == [1, 2, 5, 5, 6, 9]


@pytest.mark.parametrize("lista", [[], [7], [1, 2, 3], [3, 2, 1]])
def test_casos_de_borde_de_orden(lista):
    assert ordenar_por_insercion(lista) == sorted(lista)


def test_no_modifica_la_lista_original():
    original = [3, 1, 2]
    ordenar_por_insercion(original)
    assert original == [3, 1, 2]


def test_ordena_con_clave_sin_distinguir_mayusculas():
    productos = [("P2", "Inca Kola"), ("P1", "agua"), ("P3", "Chorizo")]
    ordenados = ordenar_por_insercion(productos, clave=lambda p: p[1].lower())
    assert [p[1] for p in ordenados] == ["agua", "Chorizo", "Inca Kola"]


def test_es_estable_con_elementos_iguales():
    datos = [("b", 1), ("a", 1), ("c", 0)]
    assert ordenar_por_insercion(datos, clave=lambda d: d[1]) == [("c", 0), ("b", 1), ("a", 1)]


def test_coincide_con_sorted_en_listas_aleatorias():
    azar = random.Random(7)
    for _ in range(50):
        lista = [azar.randint(-20, 20) for _ in range(azar.randint(0, 30))]
        assert ordenar_por_insercion(lista) == sorted(lista)


# ---------- busqueda_binaria ----------
def test_encuentra_primero_medio_y_ultimo():
    lista = [1, 3, 5, 7, 9, 11]
    assert busqueda_binaria(lista, 1) == 0
    assert busqueda_binaria(lista, 5) == 2
    assert busqueda_binaria(lista, 11) == 5


@pytest.mark.parametrize("buscado", [0, 4, 12])
def test_devuelve_menos_uno_si_no_esta(buscado):
    assert busqueda_binaria([1, 3, 5, 7, 9, 11], buscado) == -1


def test_lista_vacia_y_un_elemento():
    assert busqueda_binaria([], 3) == -1
    assert busqueda_binaria([3], 3) == 0
    assert busqueda_binaria([3], 4) == -1


def test_busqueda_con_clave():
    productos = ordenar_por_insercion([("P2", "Inca Kola"), ("P1", "agua"), ("P3", "Chorizo")], clave=lambda p: p[1].lower())
    pos = busqueda_binaria(productos, "chorizo", clave=lambda p: p[1].lower())
    assert productos[pos][0] == "P3"


def test_busqueda_coincide_con_la_busqueda_lineal():
    azar = random.Random(11)
    lista = ordenar_por_insercion([azar.randint(0, 100) for _ in range(60)])
    for buscado in range(-2, 105):
        pos = busqueda_binaria(lista, buscado)
        assert (pos != -1) == (buscado in lista)
        if pos != -1:
            assert lista[pos] == buscado
