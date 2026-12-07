# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación
# Código: 213022_883
# Fase 5 - Evaluación Final POA
# Problema 3: Inventario y reabastecimiento
# Estudiante: Maria Paula Gutierrez Callejas 
# Matriz de inventario
inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Cable HDMI", 10, 10],
    ["A005", "Memoria USB", 2, 12]
]

# Función para calcular la cantidad a pedir
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# Encabezado del informe
print("=" * 50)
print("INFORME DE REABASTECIMIENTO DE INVENTARIO")
print("=" * 50)

print(f"{'Artículo':<25}{'Cantidad a pedir':>20}")
print("-" * 50)

# Recorrido de la matriz
for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print(f"{nombre:<25}{cantidad:>20}")

print("=" * 50)
print("Fin del informe.")
