productos = {
    "Lápiz de grafito HB": 1000,
    "Borrador de nata": 1200,
    "Cuaderno cuadriculado 100 hojas": 5500,
    "Esfero azul": 1500,
    "Marcador resaltador": 3000,
    "Regla plástica 30 cm": 2000,
    "Tijeras escolares": 4000,
    "Colbón escolar 60 ml": 3500,
    "Carpeta de cartón tamaño carta": 2500,
    "Block de hojas blancas 50 hojas": 6000
}

print("Bienvenido a la tienda\n")

while True:
    total = 0
    print("Lista de productos disponibles:")
    numero_producto = 1
    for nombre_producto in productos:
        print(numero_producto, ".", nombre_producto, "-", "$", productos[nombre_producto])
        numero_producto += 1

    print("\nIngrese la cantidad de cada producto:")
    for nombre_producto in productos:
        cantidad = int(input(nombre_producto + " (cantidad): "))
        subtotal = cantidad * productos[nombre_producto]
        if cantidad > 0:
            print(cantidad, "x", nombre_producto, "=", "$", subtotal)
        total += subtotal

    print("\nValor total de la compra:", "$", total, "\n")

    opcion = input("¿Desea realizar otra compra? (s/n): ")
    if opcion.lower() != "s":
        break
