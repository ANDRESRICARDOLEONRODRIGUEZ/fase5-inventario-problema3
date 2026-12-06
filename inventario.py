
# PROBLEMA 3: CONTROL DE INVENTARIO Y REABASTECIMIENTO

# Matriz de inventario
inventario = [
    ["A001", "Arroz", 10, 20],
    ["A002", "Aceite", 25, 15],
    ["A003", "Azucar", 5, 12],
    ["A004", "Cafe", 8, 8],
    ["A005", "Leche", 3, 10]
]


# Funcion para calcular la cantidad que se debe pedir
def calcular_cantidad_pedir(stock_actual, stock_minimo):

    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


# Funcion para mostrar el informe del inventario
def mostrar_informe():

    print("========================================")
    print("       INFORME DE REABASTECIMIENTO")
    print("========================================")

    for articulo in inventario:

        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad = calcular_cantidad_pedir(
            stock_actual, stock_minimo
        )

        print("Articulo:", nombre)
        print("Cantidad a solicitar:", cantidad)
        print("----------------------------------------")


# Funcion principal
def main():
    mostrar_informe()


# Ejecutar el programa
if __name__ == "__main__":
    main()
# New Python file
