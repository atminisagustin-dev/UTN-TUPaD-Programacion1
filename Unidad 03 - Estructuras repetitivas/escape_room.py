# Ejercicio 4

# Definimos las variables iniciales propuestas en el ejercicio, agregando una para el sistema anti-spam y una para el bloqueo de alarma
ENERGIA = 100
TIEMPO = 12
CERRADURAS_ABIERTAS = 0
ALARMA = False
CODIGO_PARCIAL = ""
ANTI_SPAM = 0
BLOQUEO_ALARMA = False

print("Bienvenido a nuestra sala de escape. Debera abrir 3 cerraduras antes de que se agote el tiempo.")
# Realizamos un primer while para definir el nombre del agente
while True:
    print("Ingrese su nombre: ")
    nombre_agente = input()
    if nombre_agente.isalpha():
        break
    else:
        print("Su nombre debe contener solo letras")

print(f"Bienvenido agente {nombre_agente}. Frente a usted se encuentra una cerradura.\n")
# Ingresamos a un while con nuestras condiciones de energia, tiempo y cerraduras abiertas
while ENERGIA > 0 and TIEMPO > 0 and CERRADURAS_ABIERTAS < 3:
    # Mostramos nuestro estado actual
    print(f"Energia = {ENERGIA}\nTiempo = {TIEMPO}\nCodigo = {CODIGO_PARCIAL}\nAlarma = {ALARMA}\n")
    print("1- Forzar cerradura (costo: -20 energia, -2 tiempo)\n2- Hackear panel (costo: -10 energia, -3 tiempo)\n3- Descansar (costo: +15 energia (100 max), -1 tiempo)")
    opcion = input()
    # Ingresamos un if que en la condicion de que la alarma se encuentre activa y el tiempo menor o igual a 3 se active el bloqueo y se salga del bucle
    if ALARMA == True and TIEMPO <= 3:
        BLOQUEO_ALARMA = True
        break
    if opcion.isdigit():
        # Chequeamos el input con .isdigit
        if opcion == "1":
            print(f"{nombre_agente} intenta forzar la cerradura")
            ENERGIA -= 20
            TIEMPO -= 2
            ANTI_SPAM += 1
            # Restamos la energia y el tiempo y sumamos 1 al valor de anti-spam
            while ENERGIA < 40:
                # Ingresamos a un bucle cuando la energia sea menor a 40
                print("¡La alarma esta en peligro de activarse! Debe ingresar un numero del 1 al 3")
                opcion_riesgo = input()
                # Si se ingresa 3 se activa la alarma y se sale del bucle
                if opcion_riesgo.isdigit() and opcion_riesgo == "3":
                    print(f"¡{nombre_agente} ha activado la alarma!")
                    ALARMA = True
                    break
                # Si se ingresa 1 o 2 se evita que se active la alarma y se sale del bucle
                elif opcion_riesgo.isdigit() and opcion_riesgo == "1" or opcion_riesgo == "2":
                    print(f"{nombre_agente} ha evitado que la alarma se active. ¡Eso estuvo cerca!")
                    break
                # En cualquier otro caso se pone un mensaje de que debe ingresar un numero del 1 al 3
                else:
                    print("Debe ingresar un numero del 1 al 3")
            # Ingresamos un if de que si el anti-spam es mayor o igual a 3 se active la alarma
            if ANTI_SPAM >= 3:
                print(f"¡{nombre_agente} ha intentado forzar la cerradura demasiadas veces y se ha trabado!")
                ALARMA = True
            # En caso de que la variable de alarma no sea verdadera se abre una de las cerraduras
            if ALARMA == False:
                print(f"{nombre_agente} ha logrado forzar una de las cerraduras")
                CERRADURAS_ABIERTAS += 1
        elif opcion == "2":
            print(f"{nombre_agente} esta hackeando el panel")
            ENERGIA -= 10
            TIEMPO -= 3
            ANTI_SPAM = 0
            # Restamos la energia y el tiempo y volvemos a poner la variable anti-spam en 0
            for i in range(1,5):
                # Hacemos un for del 1 al 4 y hacemos un mensaje de progreso
                print(f"Progreso del hackeo {i}/4")
                CODIGO_PARCIAL += "@"
                # Sumamos el simbolo al codigo parcial
                if len(CODIGO_PARCIAL) >= 8:
                    print(f"{nombre_agente} ha logrado hackear el panel y la cerradura ha sido abierta")
                    CERRADURAS_ABIERTAS += 1
                    CODIGO_PARCIAL = ""
                    break
                # Si el codigo parcial es mayor o igual a 8 caracteres se abre una cerradura, el codigo parcial vuelve a estar vacio y se sale del bucle
        elif opcion == "3":
            print(f"{nombre_agente} descansa para recargar su energia")
            if ENERGIA < 85:
                ENERGIA += 15
            else:
                ENERGIA = 100
            # Realizamos un if-else para que en el caso de que la energia sea menor a 85 se sume 15 de energia, en caso contrario la energia pasa a ser 100 (maximo)
            TIEMPO -= 1
            ANTI_SPAM = 0
            # Se resta el tiempo y se regresa el anti spam a 0
            if ALARMA == True:
                ENERGIA -= 10
            # Cuando la alarma se encuentra activada restamos 10 de energia (neto positivo al descansar +5 energia)
        else:
            print("Ingrese un numero valido.")
    else:
        print("Por favor ingrese un numero\n")

# Al salir del bucle evaluar las siguientes condiciones
if CERRADURAS_ABIERTAS == 3:
    # Si las cerraduras abiertas son 3, mostrar mensaje de victoria
    print(f"{nombre_agente} has logrado abrir las 3 cerraduras y escapar de la sala. ¡Felicidades!")
    print("VICTORIA")
elif BLOQUEO_ALARMA == True and CERRADURAS_ABIERTAS < 3:
    # Si se bloqueo la alarma y no se lograron abrir las cerraduras, mostrar mensaje de derrota
    print(f"¡{nombre_agente} ha activado el sistema de seguridad de la habitación y ha quedado atrapado!")
    print("DERROTA")
elif ENERGIA <= 0 or TIEMPO <= 0:
    # Si la energia o el tiempo son igual o menor a 0, mostrar mensaje de derrota
    print(f"{nombre_agente} no logro abrir todas las cerraduras.")
    print("DERROTA")
