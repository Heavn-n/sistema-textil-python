# LISTAS (ARREGLOS)
productos = []
tallas = []
cantidades = []
precios = []

#STOCK DISPONIBLE
stock_disponible = 50

#BIENVENIDA AL SISTEMA
print("=========================================")
print("SISTEMA TEXTIL DE RECEPCIÓN Y FACTURACIÓN")
print("=========================================")
print("Bienvenido al sistema de gestión de pedidos")
print("Por favor, ingrese los datos del cliente y los modelos de polos que desea registrar.")
print("=========================================\n")

#ENTRADA DE DATOS DEL CLIENTE
    #NOMBRE DEL CLIENTE
while True:
    cliente = input("Ingrese nombre del cliente: ")
    if not cliente.strip():
        print("El nombre del cliente no puede estar vacío. Por favor, ingrese un nombre válido.")
        continue
    if len(cliente) > 50:
        print("El nombre del cliente no puede exceder los 50 caracteres. Por favor, ingrese un nom-bre más corto.")
        continue
    if len(cliente) <= 3:
        print("El nombre del cliente debe tener al menos 3 caracteres. Por favor, ingrese un nombre más largo.")
        continue
    if any(c.isdigit() for c in cliente):
        print("El nombre del cliente no puede contener números. Por favor, ingrese un nombre váli-do.")
        continue
    if not all(palabra.istitle() for palabra in cliente.split()):
        print("El nombre del cliente debe empezar con mayúscula. Por favor, ingrese un nombre váli-do.")
        continue
    if not all(c.isalpha() or c.isspace() for c in cliente):
        print("El nombre del cliente no puede contener caracteres especiales.")
        continue
    break

    #CANTIDAD DE PRODUCTOS A REGISTRAR
while True:
    try:
        cantidad_polos = int(input("Cantidad de modelos de polos que desea registrar: "))
        if cantidad_polos <= 0:
            print("La cantidad de polos debe ser un número positivo. Por favor, ingrese un valor válido.")
            continue
        break
    except ValueError:
        print("La cantidad de polos debe contener solo números. Por favor, ingrese un valor váli-do.")

#ESTRUCTURA REPETITIVA
for i in range(cantidad_polos):

    print("\nModelo", i + 1)
    while True:
        nombre_modelo = input("Ingrese nombre del modelo: ")
        if any(c.isdigit() for c in nombre_modelo):
            print("El nombre del modelo no puede contener números. Por favor, ingrese un nombre vá-lido.")
            continue
        if not nombre_modelo.strip():
            print("El nombre del modelo no puede estar vacío. Por favor, ingrese un nombre válido.")
            continue
        if len(nombre_modelo) > 20:
            print("El nombre del modelo no puede exceder los 100 caracteres. Por favor, ingrese un nombre más corto.")
            continue
        if len(nombre_modelo) < 3:
            print("El nombre del modelo debe tener al menos 3 caracteres. Por favor, ingrese un nom-bre más largo.")
            continue
        break
    while True:
        talla = input("Ingrese talla del polo (S, M, L, XL): ").upper()
        if talla not in ["S", "M", "L", "XL"]:
            print("Ingrese una talla válida.")
            continue
        break
    while True:
        try:
            cantidad = int(input("Ingrese cantidad a comprar: "))
            if cantidad <= 0:
                print("La cantidad debe ser un número positivo. Por favor, ingrese un valor váli-do.")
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

#ESTRUCTURA SELECTIVA
    if cantidad <= stock_disponible:
        tallas.append(talla)
        productos.append(nombre_modelo)
        cantidades.append(cantidad)
        precios.append(precio)
        stock_disponible -= cantidad
        print("Producto registrado correctamente.")

if len(productos) == 0:
    print("No se pudo generar la factura.")
    print("No hay productos registrados por falta de stock.")

#PROCESAMIENTO
else:
    subtotal = 0
    for i in range(len(productos)):
        subtotal += cantidades[i] * precios[i]
        igv = subtotal * 0.18
        total = subtotal + igv

#SALIDA
        print("\n========== FACTURA ==========")
        print("Cliente:", cliente)
        for i in range(len(productos)):
            print(productos[i], "- Talla:", tallas[i], "-", cantidades[i], "x", precios[i])
        print("Subtotal:", subtotal)
        print("IGV:", igv)
        print("Total:", total)
        print("=============================")
