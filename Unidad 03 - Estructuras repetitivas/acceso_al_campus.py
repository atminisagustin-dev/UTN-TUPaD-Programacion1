# Ejercicio 2

USUARIO_CORRECTO = "alumno"
CLAVE_CORRECTA = "python123"
acceso = False
# Definimos el nombre de usuario y clave y si el usuario tiene o no acceso al campus
print("Bienvenido al campus")

for i in range(1,4):
# Realizamos un for que se repita 3 veces, que seran los intentos que tendra el usuario
    usuario = input("Ingrese su nombre de usuario: ")
    if usuario == USUARIO_CORRECTO:
        # Si el usuario es igual al usuario correcto le pedimos al mismo la clave
        clave = input("Por favor ingrese su clave: ")
        if clave == CLAVE_CORRECTA:
            # Si la clave es la correcta imprimimos un mensaje de acceso concedido y la variable acceso pasa a ser verdadera, ademas de salir del bucle
            print(f"Intento {i}/3 - Usuario: {usuario} ")
            print(f"Clave: {clave} ")
            print("Acceso concedido. ")
            acceso = True
            break
        else:
            print(f"Intento {i}/3 - Usuario: {usuario} ")
            print(f"Clave: {clave} ")
            print("Credenciales invalidas")
            # Si la clave es incorrecta mostramos un mensaje de credenciales invalidas
    else:
        print("Usuario incorrecto")
        # Mostramos un mensaje cuando el usuario sea incorrecto

if not acceso:
    print("Cuenta bloqueada")
    # Si la variable acceso en falsa la cuenta es bloqueada
else:
    # Si la variable acceso es verdadero mostramos nuestro menu
    while True:
        print("Menu del campus")
        print("1) Estado  2) Cambiar clave  3) Mensaje  4) Salir")
        opcion = input("")
        if opcion.isdigit():
            if opcion == "1":
                print("Inscripto")
                # Si la opción es estado mostramos que el alumno se encuentra inscripto
            elif opcion == "2":
                print("Ingrese una nueva clave de al menos 6 caracteres: ")
                nueva_clave = input("")
                if len(nueva_clave) >= 6:
                    nueva_clave == CLAVE_CORRECTA
                    print("Clave cambiada correctamente")
                else:
                    print("Su clave debe tener como minimo 6 caracteres")
                # Si el usuario opta por cambiar la clave definimos la variable nueva_clave y si esta tiene al menos 6 caracteres pasa a ser la clave correcta
            elif opcion == "3":
                print("Cree en ti mismo, eres capaz de grandes cosas")
            elif opcion == "4":
                print("¡Hasta luego!")
                break
            else:
                print("Error: Opción fuera de rango")
        else:
            print("Error: Ingrese un numero valido")







