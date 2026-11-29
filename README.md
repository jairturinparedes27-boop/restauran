# Sumaq Ñan — sistema de restaurante

Aplicación de escritorio en **Python + PyQt6** con base de datos **SQLite**: login por roles, mantenimiento de usuarios, empleados, clientes y productos, toma de pedidos por mesa y cobro con boleta o factura en PDF. Proyecto del curso *Fundamentos de Programación* (CIIN1205P, UPN).

## Capturas

| Pedidos por mesa | Cobro |
|---|---|
| ![Pedidos](docs/pantalla_pedidos.png) | ![Cobro](docs/pantalla_caja.png) |
| **Inicio** | **Reportes** |
| ![Inicio](docs/pantalla_inicio.png) | ![Reportes](docs/pantalla_reportes.png) |

## Cómo está organizado

El sistema tiene tres capas: **interfaz** (PyQt6), **lógica** (un módulo por funcionalidad en `Dasboard/`) y **datos** (`database.py` + SQLite).

![Arquitectura](docs/arquitectura_capas.png)

```
main.py             ventana de login, panel principal y permisos por rol
database.py         GestorBaseDatos: tablas, datos de ejemplo, hash de contraseñas
algoritmos.py       ordenamiento por inserción y búsqueda binaria (hechos a mano)
validaciones.py     DNI (8 dígitos), RUC (11) y teléfono (9) con largo exacto
demo_algoritmos.py  demostración y medición de tiempos de los algoritmos
Dasboard/           un archivo por módulo: Empleados, Usuario, Clientes, Productos,
                    Categoria, insumos, Pedidos, Resumen, Caja, Inicio, Reportes
tests/              pruebas automáticas con pytest
docs/               imágenes y diagramas (modelo de datos, flujo del cobro)
```

Modelo de datos (10 tablas) y flujo del cobro: [`docs/modelo_datos.png`](docs/modelo_datos.png) y [`docs/flujo_cobro.png`](docs/flujo_cobro.png).

## Instalación

```
pip install -r requirements.txt
```

En Anaconda usa `pip install "PyQt6==6.6.1" "PyQt6-Qt6==6.6.1"`: las versiones más nuevas no cargan porque Anaconda trae una versión antigua de las bibliotecas de Visual C++.

## Ejecutar

```
python main.py
```

La primera vez se crea `restaurante.db` con datos de ejemplo. Usuarios iniciales: `admin`, `cajero` y `mozo`, todos con contraseña `1234`. **Cámbialas** desde el módulo Usuarios.

## Desarrollo

```
python dev.py                     # reinicia la app cada vez que guardas un .py o .ui
python dev.py --rol Administrador # entra directo al panel (también Cajero o Mozo)
```

Al guardar un `.ui` en Qt Designer, `dev.py` regenera su `ui_*.py`, salvo que desaparezca algún widget que el código pueda estar usando.

## Pruebas

```
pip install -r requirements-dev.txt
python -m pytest
```

Son 98 pruebas. Cada prueba usa una base de datos temporal (nunca toca `restaurante.db`) y la interfaz se crea sin mostrarse. Pasa las pruebas antes de subir cambios.

## Roles

| Rol | Módulos |
|---|---|
| Administrador | Todos |
| Cajero | Clientes, Productos, Pedidos |
| Mozo | Clientes, Pedidos |

Solo estos tres cargos pueden tener usuario. El rol de un usuario es el cargo de su empleado.

## Ventas

Cada cobro se guarda en las tablas `ventas` y `detalle_ventas` con fecha, método de pago, cliente, quién cobró y número correlativo (`B001-00000001` para boletas, `F001-00000001` para facturas). Los PDF se guardan en `boletas/` y `facturas/`.

- **Inicio:** ventas y pedidos del día, platos disponibles, productos con 10 unidades o menos (e insumos bajo su mínimo), mesas abiertas y últimas ventas.
- **Reportes:** ventas entre dos fechas con su total, número de ventas y ticket promedio; se actualiza al cambiar las fechas y con doble clic se ve el detalle de una venta. Se exportan a Excel (hojas de ventas, productos vendidos y métodos de pago) o a PDF; por defecto se guardan en `reportes/`.
- **Insumos:** materia prima con código, categoría, stock actual, stock mínimo, unidad y precio. Los que están en su mínimo o por debajo se marcan en rojo y aparecen como alerta en Inicio.

## Algoritmos propios

`algoritmos.py` contiene dos algoritmos programados sin `sorted()` ni `index()`:

- `ordenar_por_insercion(lista, clave=None)`: devuelve una lista nueva ordenada (costo O(n²)). Se usa para mostrar los productos en orden alfabético en el módulo Productos.
- `busqueda_binaria(lista_ordenada, buscado, clave=None)`: devuelve la posición o `-1` (costo O(log n)).

`python demo_algoritmos.py` los prueba con los productos reales y mide cuánto tardan frente a la búsqueda lineal.

## Validaciones de datos

Las cajas de texto solo aceptan dígitos (`Dasboard/estilo.py`) y `validaciones.py` comprueba al guardar: DNI de 8 dígitos, RUC de 11 dígitos que empieza con 10, 15, 16, 17 o 20, y teléfono de 9 dígitos que empieza con 9 (opcional).

## Equipo

Monteza Milian José Luis · Turín Paredes Jair Hans · Muñoz Tamaya Jimi Alexander · Vásquez Larrauri Leandro César · Mullisaca Mamani Gonzalo Yagami

Docente: Charles Dummar Camasca Macedo.
