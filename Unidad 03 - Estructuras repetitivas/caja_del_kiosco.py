# Ejericicio 1

print("Bienvenido, por favor ingrese su nombre (solo letras): ")

while True:
    nombre = input("")
    if nombre.isalpha():
        break
    else:
        print("Por favor ingrese un nombre valido. ")
# Hacemos un primer bucle para validar el nombre del comprador

print(f"¡Bienvenido {nombre}! Ingrese la cantidad de productos que comprara: ")

while True:
    productos = input()
    if productos.isdigit() and int(productos) > 0:
        productos = int(productos)
        break
    # Validamos que se ingrese un numero mayor a 0 y salimos del bucle
    elif productos.isdigit() and int(productos) == 0:
        print("Por favor ingrese un numero mayor a 0: ")
    else:
        print("Por favor ingrese un numero entero:")


precio_sin_descuentos = 0
precio_con_descuentos = 0
# Creamos variables para guardar el precio con y sin descuento
for i in range(1,productos+1):
# Creamos un for que vaya del uno a la cantidad de productos ingresada por el usuario
    while True:
        precio = input(f"Ingrese el precio del producto {i}: ")
        # Pedimos el precio del producto y lo validamos
        if precio.isdigit():
            precio = int(precio)
            break
        else:
            print("Por favor ingrese un numero entero: ")
    
    precio_sin_descuentos += precio
    # Sumamos el valor del precio a nuestro precio sin descuentos

    while True:
        descuento = input(f"¿Tiene el producto {i} descuento? (S/N): ").lower()
        # Pedimos si el producto contiene descuento y lo guardamos en minuscula
        if descuento == "s" or descuento == "n":
            break
        else:
            print('Por favor ingrese "S" o "N": ')
    
    print(f'Producto {i} - Precio: {precio} - Descuento: "{descuento.upper()}" ')
    # Mostramos un mensaje con el numero de producto, su precio y si tiene o no descuento

    if descuento == "s":
        precio_con_descuentos += precio * 0.9
    # Si el producto tiene descuento guardamos el precio * 0.9 (90% del valor) en precio con descuentos
    else:
        precio_con_descuentos += precio
    # Si no tiene descuentos simplemente guardamos el precio en el precio con descuntos

ahorro = precio_sin_descuentos - precio_con_descuentos
# Definimos el ahorro restandole el precio con descuentos al precio sin descuentos
promedio = precio_con_descuentos / productos
# Definimos el promedio dividiendo nuestro precio con descuentos por la cantidad de productos

print(f"Cliente: {nombre}")
print(f"Cantidad de productos: {productos}")
print(f"Total sin descuentos: ${precio_sin_descuentos}")
print(f"Total con descuentos: ${precio_con_descuentos:.2f}")
print(f"Ahorro: ${ahorro:.2f}")
print(f"Promedio por producto: ${promedio:.2f}")
# Mostramos los datos finales, los ultimos tres con .2f

