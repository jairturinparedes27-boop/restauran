"""Validaciones de documentos y teléfonos (funciones puras, sin PyQt6).

Las cajas de texto ya impiden escribir letras (Dasboard/estilo.py -> solo_numeros)
y limitan el largo máximo. Estas funciones comprueban además el largo EXACTO al
guardar, que es lo que faltaba.
"""

PREFIJOS_RUC = ("10", "15", "16", "17", "20")


def _solo_digitos(texto):
    """True si el texto tiene al menos un carácter y todos son dígitos 0-9."""
    return bool(texto) and texto.isascii() and texto.isdigit()


def dni_valido(texto):
    """Un DNI peruano tiene exactamente 8 dígitos."""
    return _solo_digitos(texto) and len(texto) == 8


def ruc_valido(texto):
    """Un RUC tiene 11 dígitos y empieza con 10, 15, 16, 17 o 20."""
    return _solo_digitos(texto) and len(texto) == 11 and texto[:2] in PREFIJOS_RUC


def documento_valido(texto):
    """Acepta un DNI (8 dígitos) o un RUC (11 dígitos)."""
    return dni_valido(texto) or ruc_valido(texto)


def telefono_valido(texto):
    """El teléfono es opcional; si se escribe debe tener 9 dígitos y empezar con 9."""
    if texto == "":
        return True
    return _solo_digitos(texto) and len(texto) == 9 and texto[0] == "9"
