# Ejercicio 5

print("¡Bienvenido a la arena de los gladiadores! ¿Estas listo para luchar por gloria y honor?\n")

while True:
    print("¿Cual es tu nombre valiente gladiador?")
    nombre_gladiador = input("")
    if nombre_gladiador.isalpha():
        print(f"{nombre_gladiador}, ¡espero estes listo para una feroz batalla!")
        break
    else:
        print("Error: Solo se permiten letras")
# Le pedimos el nombre a nuestro jugador y validamos que contenga solo letras

VIDA_GLADIADOR = 100
VIDA_ENEMIGO = 100
POCIONES_VIDA = 3
DAÑO_PESADO = 15
DAÑO_ENEMIGO = 12
TURNO_GLADIADOR = True
CRITICO = DAÑO_PESADO * 1.5
# Definimos las variables iniciales agregando una para cuando un golpe es critico

while VIDA_GLADIADOR > 0 and VIDA_ENEMIGO > 0:
    # Ingresamos a un bucle que se mantiene activo mientras la vida del jugador y el enemigo sea mayor a 0
    if TURNO_GLADIADOR == True:
        print(f"{nombre_gladiador} - {VIDA_GLADIADOR} HP\nCERBERO - {VIDA_ENEMIGO} HP\nELIXIR DE VIDA - {POCIONES_VIDA}\n")
        # Mostramos el estado del jugador y el enemigo
        print("ELIGE TU MOVIMIENTO\n1- ATAQUE PESADO\n2- RÁFAGA VELOZ\n3- BEBER ELIXIR")
        opcion = input()
        if opcion.isdigit():
            if opcion == "1":
                if VIDA_ENEMIGO < 20:
                    VIDA_ENEMIGO -= CRITICO
                    print("¡Tu ataque ha sido muy efectivo!")
                    print(f"¡Atacaste al enemigo por {CRITICO} HP")
                else:
                    VIDA_ENEMIGO -= DAÑO_PESADO
                    print(f"¡Atacaste al enemigo por {DAÑO_PESADO} HP")
                # Variable if else para determinar si el ataque es critico o no
                TURNO_GLADIADOR = False
            elif opcion == "2":
                for i in range(1,4):
                    VIDA_ENEMIGO -= 5
                    print("> Golpe conectado por 5 HP")
                # Realizamos un bucle for para la rafaga
                TURNO_GLADIADOR = False
            elif opcion == "3":
                if POCIONES_VIDA > 0:
                    VIDA_GLADIADOR += 30
                    POCIONES_VIDA -= 1
                    print("¡Bebes un elixir y recuperas 30 HP!")
                else:
                    print("¡Ya no te quedan elixires!")
                # Haya o no pociones restantes el turno del jugador se termina
                TURNO_GLADIADOR = False
            else:
                print("Ingrese un numero valido")
        else:
            print("Debe ingresar un numero")
    elif not TURNO_GLADIADOR:
        VIDA_GLADIADOR -= DAÑO_ENEMIGO
        print(f"¡Cerbero ha atacado a {nombre_gladiador} por {DAÑO_ENEMIGO} HP!")
        # El enemigo realiza su ataque y vuelve a ser el turno del jugador
        TURNO_GLADIADOR = True
# Cuando la vida del jugador o el enemigo llega a 0 se sale del bucle y se evalua quien gana
if VIDA_GLADIADOR > 0:
    print(f"¡VICTORIA! - {nombre_gladiador} ha ganado el combate")
else:
    print("DERROTA - Cerbero te ha derrotado")
    

