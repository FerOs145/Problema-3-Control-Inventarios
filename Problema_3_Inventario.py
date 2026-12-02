
# Fase 5 - Evaluación Final POA
# Problema 3 - Control de inventarios
# Autor: FERNEY OSWALDO CANTICUS ORTIZ

# Matriz de inventario
# Código, nombre, stock actual y stock mínimo

inventario = [
    ["A001", "Cuadernos", 10, 25],
    ["A002", "Lapices", 30, 20],
    ["A003", "Borradores", 5, 15],
    ["A004", "Marcadores", 20, 20],
    ["A005", "Carpetas", 8, 18]
]

# Funcion para calcular la cantidad a solicitar
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Encabezado del informe
print("=" * 65)
print("SISTEMA DE CONTROL DE INVENTARIOS")
print("=" * 65)

print(f"{'Articulo':<15}{'Stock actual':<15}"
      f"{'Stock minimo':<15}{'Cantidad a pedir':<20}")

print("-" * 65)

# Recorrido de la matriz de inventario
for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedido = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar los resultados
    print(f"{nombre:<15}{stock_actual:<15}"
          f"{stock_minimo:<15}{cantidad_pedido:<20}")

print("=" * 65)
print("Proceso de inventario finalizado.")
