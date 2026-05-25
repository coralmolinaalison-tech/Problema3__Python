# Nombre del estudiante: Alisson Coral Molina
# Problema 3: Control de Inventario en Python

# Matriz del inventario
inventario = [
    [101, "Cuadernos", 8, 20],
    [102, "Lapices", 25, 15],
    [103, "Borradores", 5, 12],
    [104, "Marcadores", 18, 18],
    [105, "Carpetas", 3, 10]
]

# Función para calcular la cantidad a solicitar
def calcular_cantidad_pedir(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir

# Función para mostrar el informe
def mostrar_pedidos(matriz_inventario):

    print("INFORME DE INVENTARIO")
    print("--------------------------------")

    for articulo in matriz_inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"Código: {codigo}")
        print(f"Artículo: {nombre}")
        print(f"Stock actual: {stock_actual}")
        print(f"Stock mínimo: {stock_minimo}")
        print(f"Cantidad a solicitar: {cantidad}")
        print("--------------------------------")

# Ejecutar el programa
mostrar_pedidos(inventario)