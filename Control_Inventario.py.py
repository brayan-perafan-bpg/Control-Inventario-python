
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 3: Control de Inventario 

Autor: BRAYAN ANDRES PERAFAN GALEANO
"""

# ---------------------------------------------------------------
# DATOS INICIALES
# Matriz de inventario con el formato:
# [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo]
# ---------------------------------------------------------------
inventario = [
    ["A001", "Cuaderno", 10, 15],
    ["A002", "Lápiz", 50, 30],
    ["A003", "Borrador", 20, 20],
    ["A004", "Regla", 0, 8],
    ["A005", "Marcador", 3, 12],
    ["A006", "Carpeta", 7, 10],
]


# ---------------------------------------------------------------
# MÓDULO 1: calcular la cantidad exacta a pedir de un artículo
# ---------------------------------------------------------------
def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Recibe el stock actual y el stock mínimo requerido de un artículo.
    - Si stock_actual < stock_minimo: pedir (stock_minimo - stock_actual).
    - Si stock_actual >= stock_minimo: pedir 0.
    """
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0
    return cantidad


# ---------------------------------------------------------------
# MÓDULO 2: recorrer la matriz y mostrar el reporte de pedidos
# ---------------------------------------------------------------
def mostrar_reporte(matriz):
    """
    Recorre la matriz de inventario y muestra, por cada artículo,
    su nombre y la cantidad exacta que se debe solicitar.
    """
    print("=" * 40)
    print("   REPORTE DE REABASTECIMIENTO")
    print("=" * 40)

    total_a_reabastecer = 0  # contador de artículos con pedido pendiente

    for fila in matriz:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad = calcular_cantidad_a_pedir(stock_actual, stock_minimo)

        print(f"{nombre} ({codigo}): pedir {cantidad} unidades")

        if cantidad > 0:
            total_a_reabastecer = total_a_reabastecer + 1

    print("-" * 40)
    print(f"Artículos que requieren reabastecimiento: {total_a_reabastecer}")
    print("=" * 40)


# ---------------------------------------------------------------
# PROGRAMA PRINCIPAL
# ---------------------------------------------------------------
mostrar_reporte(inventario)
