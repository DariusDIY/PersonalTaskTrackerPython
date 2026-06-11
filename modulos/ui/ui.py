def mostrar_menu():
  print("\n======MENU KANBAN======")
  print("1. Crear nueva tarea")
  print("2. Ver tareas pendientes(Por Prioridad)")
  print("3. Ver tareas completadas")
  print("4. Ver todas las tareas")
  print("5. Marcar tarea completada")
  print("0. Salir\n")
  
def seleccionar_opcion():
    try:
        opcion = input("Seleccione una opción: ")
        opcion_seleccionada = int(opcion)
        if opcion_seleccionada < 0 or opcion_seleccionada > 5:
            print("La opción seleccionada no es valida - Seleccione una opción entre 0 y 5\n")
            return -1
        return opcion_seleccionada
    except ValueError:
        print("La opción seleccionada debe ser numérica - Seleccione una opción entre 0 y 5\n")
        return -1