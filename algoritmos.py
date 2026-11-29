"""Algoritmos propios de ordenamiento y búsqueda.

Se programan "a mano" (sin usar sorted() ni list.index()) para practicar los
fundamentos del curso. Son pequeños, no dependen de PyQt6 ni de la base de datos
y por eso se pueden probar solos (tests/test_algoritmos.py).
"""


def _identidad(x):
    """Clave por defecto: compara los elementos tal cual son."""
    return x


def ordenar_por_insercion(elementos, clave=None):
    """Devuelve una lista NUEVA ordenada de menor a mayor (método de inserción).

    Idea: se recorre la lista y cada elemento se "inserta" en su lugar dentro de
    la parte que ya está ordenada, igual que al ordenar cartas en la mano.

    - elementos: cualquier lista (o tupla) de datos.
    - clave: función que dice QUÉ se compara. Ej.: clave=lambda p: p[1].lower()
      ordena productos por su nombre sin distinguir mayúsculas.
    La lista original no se modifica. Es estable: si dos elementos son iguales,
    conservan su orden relativo. Costo: O(n²) comparaciones en el peor caso.
    """
    if clave is None:
        clave = _identidad
    resultado = list(elementos)               # copia: no tocamos la original
    for i in range(1, len(resultado)):
        actual = resultado[i]                 # elemento que vamos a insertar
        valor = clave(actual)
        j = i - 1
        # desplazamos a la derecha los que son mayores que 'actual'
        while j >= 0 and clave(resultado[j]) > valor:
            resultado[j + 1] = resultado[j]
            j -= 1
        resultado[j + 1] = actual             # lo colocamos en su hueco
    return resultado


def busqueda_binaria(ordenada, buscado, clave=None):
    """Devuelve la POSICIÓN de 'buscado' en una lista YA ORDENADA, o -1 si no está.

    Idea: se mira el elemento del medio; si es el buscado, listo; si el buscado es
    mayor, se descarta la mitad izquierda; si es menor, la derecha. Así cada
    paso descarta la mitad de los datos. Costo: O(log n) comparaciones.

    IMPORTANTE: la lista debe estar ordenada con la misma 'clave' que se use aquí.
    """
    if clave is None:
        clave = _identidad
    inicio, fin = 0, len(ordenada) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        valor = clave(ordenada[medio])
        if valor == buscado:
            return medio
        if valor < buscado:
            inicio = medio + 1                # buscamos en la mitad derecha
        else:
            fin = medio - 1                   # buscamos en la mitad izquierda
    return -1
