from PyQt6 import QtWidgets
from PyQt6.QtCore import Qt, QRegularExpression
from PyQt6.QtGui import QColor, QPalette, QRegularExpressionValidator

Modo = QtWidgets.QHeaderView.ResizeMode

# Mismo estilo que las tablas de Dasboard.ui, para tablas creadas desde el código
ESTILO_TABLA = """
QTableWidget {
    color: #2c3e50;
    background-color: #ffffff;
    gridline-color: #e0e0e0;
    selection-background-color: #34495e;
    selection-color: #ffffff;
    border: 1px solid #dcdcdc;
}
QHeaderView::section {
    background-color: #2c3e50;
    color: white;
    padding: 4px;
    border: none;
    font-weight: bold;
}
"""


def ajustar_tabla(tabla, columnas_flexibles=None):
    """Oculta los números de fila y reparte el ancho de la tabla: las columnas flexibles
    se reparten el espacio libre y las demás se ajustan a su contenido.
    Sin columnas_flexibles, todas las columnas se reparten el ancho por igual."""
    tabla.verticalHeader().setVisible(False)
    cabecera = tabla.horizontalHeader()
    cabecera.setDefaultAlignment(Qt.AlignmentFlag.AlignCenter)
    cabecera.setStretchLastSection(False)
    cabecera.setMinimumSectionSize(80)
    for columna in range(tabla.columnCount()):
        if columnas_flexibles is None or columna in columnas_flexibles:
            cabecera.setSectionResizeMode(columna, Modo.Stretch)
        else:
            cabecera.setSectionResizeMode(columna, Modo.ResizeToContents)


def solo_numeros(campo, max_digitos):
    """Hace que un QLineEdit solo acepte dígitos, hasta max_digitos (DNI 8, RUC 11, celular 9)."""
    patron = QRegularExpression(rf"\d{{0,{max_digitos}}}")
    campo.setValidator(QRegularExpressionValidator(patron, campo))
    campo.setMaxLength(max_digitos)


def aplicar_tema_claro(app):
    """Fija los colores de la aplicación para que se vea igual con el tema claro o el oscuro de Windows.
    Sin esto, el texto sin color propio sigue el tema del sistema y puede quedar blanco sobre blanco."""
    try:
        app.styleHints().setColorScheme(Qt.ColorScheme.Light)
    except AttributeError:
        pass  # versiones de Qt sin esta opción
    app.setStyle("Fusion")
    paleta = QPalette()
    texto = QColor("#2c3e50")
    for rol, color in (
        (QPalette.ColorRole.Window, "#f5f6f7"),
        (QPalette.ColorRole.WindowText, "#2c3e50"),
        (QPalette.ColorRole.Base, "#ffffff"),
        (QPalette.ColorRole.AlternateBase, "#f9f9f9"),
        (QPalette.ColorRole.Text, "#2c3e50"),
        (QPalette.ColorRole.Button, "#e9ecef"),
        (QPalette.ColorRole.ButtonText, "#2c3e50"),
        (QPalette.ColorRole.ToolTipBase, "#ffffff"),
        (QPalette.ColorRole.ToolTipText, "#2c3e50"),
        (QPalette.ColorRole.Highlight, "#34495e"),
        (QPalette.ColorRole.HighlightedText, "#ffffff"),
        (QPalette.ColorRole.PlaceholderText, "#7f8c8d"),
    ):
        paleta.setColor(rol, QColor(color))
    app.setPalette(paleta)
