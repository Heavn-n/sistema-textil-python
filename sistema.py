productos = []
cantidades = []
precios = []

stock_disponible = 50

print("=========================================")
print("SISTEMA TEXTIL DE RECEPCIÓN Y FACTURACIÓN")
print("=========================================")
print("Bienvenido al sistema de gestión de pedidos")
print("Por favor, ingrese los datos del cliente y los productos que desea registrar.")
print("=========================================\n")

while True:
    cliente = input("Ingrese nombre del cliente: ")
    if not cliente.strip():
        print("El nombre del cliente no puede estar vacío. Por favor, ingrese un nombre válido.")
        continue
    if len(cliente) > 50:
        print("El nombre del cliente no puede exceder los 50 caracteres. Por favor, ingrese un nombre más corto.")
        continue
    if len(cliente) <= 3:
        print("El nombre del cliente debe tener al menos 3 caracteres. Por favor, ingrese un nombre más largo.")
        continue
    if any(c.isdigit() for c in cliente):
        print("El nombre del cliente no puede contener números. Por favor, ingrese un nombre válido.")
        continue
    if not all(palabra.istitle() for palabra in cliente.split()):
        print("El nombre del cliente debe empezar con mayúscula. Por favor, ingrese un nombre válido.")
        continue
    if not all(c.isalpha() or c.isspace() for c in cliente):
        print("El nombre del cliente no puede contener caracteres especiales.")
        continue
    break

while True:
    try:
        cantidad_productos = int(input("Cantidad de productos que desea registrar: "))
        if cantidad_productos <= 0:
            print("La cantidad de productos debe ser un número positivo. Por favor, ingrese un valor válido.")
            continue
        break
    except ValueError:
        print("La cantidad de productos debe contener solo números. Por favor, ingrese un valor válido.")

for i in range(cantidad_productos):

    print("\nProducto", i + 1)
    while True:
        nombre_producto = input("Ingrese nombre del producto: ")
        if any(c.isdigit() for c in nombre_producto):
            print("El nombre del producto no puede contener números. Por favor, ingrese un nombre válido.")
            continue
        if not nombre_producto.strip():
            print("El nombre del producto no puede estar vacío. Por favor, ingrese un nombre válido.")
            continue
        if len(nombre_producto) > 100:
            print("El nombre del producto no puede exceder los 100 caracteres. Por favor, ingrese un nombre más corto.")
            continue
        if len(nombre_producto) < 3:
            print("El nombre del producto debe tener al menos 3 caracteres. Por favor, ingrese un nombre más largo.")
            continue
        break
    while True:
        try:
            cantidad = int(input("Ingrese cantidad: "))
            if cantidad <= 0:
                print("La cantidad debe ser un número positivo. Por favor, ingrese un valor válido.")
                continue
            break
        except ValueError:
            print("La cantidad debe contener solo números. Por favor, ingrese un valor válido.")
    while True:
        try:
            precio = float(input("Ingrese precio unitario: "))
            if precio <= 0:
                print("El precio debe ser un número positivo. Por favor, ingrese un valor válido.")
                continue
            break
        except ValueError:
            print("El precio debe contener solo números. Por favor, ingrese un valor válido.")

    if cantidad <= stock_disponible:

        productos.append(nombre_producto)
        cantidades.append(cantidad)
        precios.append(precio)

        stock_disponible -= cantidad

        print("Producto registrado correctamente.")

if len(productos) == 0:
    print("No se pudo generar la factura.")
    print("No hay productos registrados por falta de stock.")
    
else:

    subtotal = 0

    for i in range(len(productos)):
        subtotal += cantidades[i] * precios[i]

        igv = subtotal * 0.18
        total = subtotal + igv

        print("\n========== FACTURA ==========")
        print("Cliente:", cliente)

        for i in range(len(productos)):
            print(productos[i], "-", cantidades[i], "x", precios[i])

        print("Subtotal:", subtotal)
        print("IGV:", igv)
        print("Total:", total)
        print("=============================")
