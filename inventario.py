# MATRIZ DE INVENTARIO
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    [101, "Teclado", 5, 10],
    [102, "Mouse", 15, 10],
    [103, "Monitor", 3, 8],
    [104, "USB", 20, 15],
    [105, "Audifonos", 2, 6]
]

# FUNCION PARA CALCULAR LA CANTIDAD A PEDIR

def calcular_pedido(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0

# MOSTRAR RESULTADOS

print("===== LISTA DE PEDIDOS =====\n")

for articulo in inventario:

    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    print("Codigo:", codigo)
    print("Articulo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock minimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
    print("-----------------------------")