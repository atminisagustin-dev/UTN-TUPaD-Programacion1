# Ejercicio 3

lunes1 = ""
lunes2 = ""
lunes3 = ""
lunes4 = ""
ocupados_lunes = 0
martes1 = ""
martes2 = ""
martes3 = ""
ocupados_martes = 0

# Al no poder utilizar listas definimos variables para cada uno de los turnos de los lunes y de los martes
# Tambien definimos variables que guarden la cantidad de turnos ocupados para luego comparar que dia tiene mas turnos ocupados

print("Bienvenido a nuestra agenda")
while True:
    print("Por favor ingrese su nombre: ")
    nombre_operador = input("")
    if nombre_operador.isalpha():
        break
    else:
        print("Ingrese un nombre valido")
# Ingresamos a un primer bucle para definir el nombre del operador

while True:
    print("1) Reservar turno\n2) Cancelar turno\n3) Ver agenda del dia\n4) Ver resumen general\n5) Cerrar sistema")
    # Mostramos nuestro menu
    numero = input()
    # Hacemos que el usuario ingrese un numero
    if numero.isdigit():
        if numero == "1":
             while True:
                print("¿Para que dia desea reservar su turno?\n1) Lunes\n2) Martes")
                dia = input()
                print("Ingrese el nombre del paciente: ")
                nombre_paciente = input("")
                # Pedimos dia del turno y nombre del paciente
                if dia.isdigit() and nombre_paciente.isalpha():
                    # Validamos con isdigit y isalpha
                    nombre_paciente_lower = nombre_paciente.lower()
                    # Creamos una variable para almacenar los nombres de los pacientes con minuscula
                    if dia == "1":
                        if nombre_paciente_lower == lunes1 or nombre_paciente_lower == lunes2 or nombre_paciente_lower == lunes3 or nombre_paciente_lower == lunes4:
                            # Utilizamos or para no usar listas, si el nombre del paciente coincide con uno guardado en los turnos mostramos que ya se encuentra reservado para ese nombre
                            print(f"Ya hay un turno reservado para {nombre_paciente} el lunes")
                        elif lunes1 == "":
                            lunes1 = nombre_paciente_lower
                            print(f"Turno reservado para {nombre_paciente} el lunes")
                        elif lunes2 == "":
                            lunes2 = nombre_paciente_lower
                            print(f"Turno reservado para {nombre_paciente} el lunes")
                        elif lunes3 == "":
                            lunes3 = nombre_paciente_lower
                            print(f"Turno reservado para {nombre_paciente} el lunes")
                        elif lunes4 == "":
                            lunes4 = nombre_paciente_lower
                            print(f"Turno reservado para {nombre_paciente} el lunes")
                        else:
                            print("No hay turnos disponibles para el lunes")
                        # Guardamos los nombres en los turnos, si todos se encuentran ocupados no hay turnos disponibles para el dia
                    elif dia == "2":
                        if nombre_paciente_lower == martes1 or nombre_paciente_lower == martes2 or nombre_paciente_lower == martes3:
                            print(f"Ya hay un turno reservado para {nombre_paciente} el martes")
                        elif martes1 == "":
                            martes1 = nombre_paciente_lower
                            print(f"Turno reservado para {nombre_paciente} el martes")
                        elif martes2 == "":
                            martes2 = nombre_paciente_lower
                            print(f"Turno reservado para {nombre_paciente} el martes")
                        elif martes3 == "":
                            martes3 = nombre_paciente_lower
                            print(f"Turno reservado para {nombre_paciente} el martes")
                        else:
                            print("No hay turnos disponibles para el martes")
                    else:
                        print("Dia invalido")
                        continue
                    break
                else:
                    print("Datos invalidos, por favor ingrese un numero valido para el dia y un nombre valido para el paciente")
        elif numero == "2":
            while True:
                print("¿Para que dia desea cancelar su turno?\n1) Lunes\n2) Martes")
                cancelar_dia = input()
                print("Ingrese el nombre del paciente: ")
                cancelar_nombre = input("")
                # Definimos variables para el dia que se esta cancelando y el nombre del paciente que quiere cancelar
                if cancelar_dia.isdigit() and cancelar_nombre.isalpha():
                    cancelar_nombre_lower = cancelar_nombre.lower()
                    if cancelar_dia == "1":
                        if cancelar_nombre_lower == lunes1.lower():
                            lunes1 = ""
                            print(f"Turno cancelado para {cancelar_nombre} el lunes")
                        elif cancelar_nombre_lower == lunes2.lower():
                            lunes2 = ""
                            print(f"Turno cancelado para {cancelar_nombre} el lunes")
                        elif cancelar_nombre_lower == lunes3.lower():
                            lunes3 = ""
                            print(f"Turno cancelado para {cancelar_nombre} el lunes")
                        elif cancelar_nombre_lower == lunes4.lower():
                            lunes4 = ""
                            print(f"Turno cancelado para {cancelar_nombre} el lunes")
                        else:
                            print("No se encontro un turno reservado para ese paciente el lunes")
                        # Si el nombre ingresando coincide con el guardado, la reserva se cancela
                    elif cancelar_dia == "2":
                        if cancelar_nombre_lower == martes1.lower():
                            martes1 = ""
                            print(f"Turno cancelado para {cancelar_nombre} el martes")
                        elif cancelar_nombre_lower == martes2.lower():
                            martes2 = ""
                            print(f"Turno cancelado para {cancelar_nombre} el martes")
                        elif cancelar_nombre_lower == martes3.lower():
                            martes3 = ""
                            print(f"Turno cancelado para {cancelar_nombre} el martes")
                        else:
                            print("No se encontro un turno reservado para ese paciente el martes")
                    else:
                        print("Dia invalido")
                        continue
                    break
                else:
                    print("Datos invalidos, por favor ingrese un numero valido para el dia y un nombre valido para el paciente")
        elif numero == "3":
            while True:
                print("¿De que dia desea ver la agenda?\n1) Lunes\n2) Martes")
                dia_agenda = input()
                if dia_agenda.isdigit():
                    if dia_agenda == "1":
                        print("Agenda del lunes:\n")
                        print(f'Turno 1: {lunes1.capitalize() if lunes1 != "" else "Libre"}')
                        print(f'Turno 2: {lunes2.capitalize() if lunes2 != "" else "Libre"}')
                        print(f'Turno 3: {lunes3.capitalize() if lunes3 != "" else "Libre"}')
                        print(f'Turno 4: {lunes4.capitalize() if lunes4 != "" else "Libre"}')
                    elif dia_agenda == "2":
                        print("Agenda del martes:\n")
                        print(f'Turno 1: {martes1.capitalize() if martes1 != "" else "Libre"}')
                        print(f'Turno 2: {martes2.capitalize() if martes2 != "" else "Libre"}')
                        print(f'Turno 3: {martes3.capitalize() if martes3 != "" else "Libre"}')
                    # Mostramos el nombre guardado con .capitalize si el valor del dia no se encuentra vacio. Si se encuentra vacio se muestra "Libre"
                    else:
                        print("Ingrese un numero valido")
                        continue
                    break
                else:
                    print("Ingrese un numero valido")
        elif numero == "4":
            print("Resumen general:\n")
            print("Lunes:")
            print(f'Turno 1: {lunes1.capitalize() if lunes1 != "" else "Libre"}')
            print(f'Turno 2: {lunes2.capitalize() if lunes2 != "" else "Libre"}')
            print(f'Turno 3: {lunes3.capitalize() if lunes3 != "" else "Libre"}')
            print(f'Turno 4: {lunes4.capitalize() if lunes4 != "" else "Libre"}\n')
            print("Martes:")
            print(f'Turno 1: {martes1.capitalize() if martes1 != "" else "Libre"}')
            print(f'Turno 2: {martes2.capitalize() if martes2 != "" else "Libre"}')
            print(f'Turno 3: {martes3.capitalize() if martes3 != "" else "Libre"}')

            if lunes1 != "":
                ocupados_lunes += 1
            if lunes2 != "":
                ocupados_lunes += 1
            if lunes3 != "":
                ocupados_lunes += 1
            if lunes4 != "":
                ocupados_lunes += 1
            if martes1 != "":
                ocupados_martes += 1
            if martes2 != "":
                ocupados_martes += 1
            if martes3 != "":
                ocupados_martes += 1
            # Cuando los dias no se encuentran vacios, sumamos al valor de las variables de ocupados
            if ocupados_lunes > ocupados_martes:
                print("El dia con mas turnos ocupados es el lunes")
            elif ocupados_martes > ocupados_lunes:
                print("El dia con mas turnos ocupados es el martes")
            else:
                print("Ambos dias tienen la misma cantidad de turnos ocupados")
        elif numero == "5":
            print("¡Hasta luego!")
            break
        else:
            print("Ingrese un numero valido")
    else:
        print("Ingrese un numero valido")
        


