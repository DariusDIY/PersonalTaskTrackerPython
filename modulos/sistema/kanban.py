from .tools import imprimir_tareas, imprimir_categorias, imprimir_prioridades, archivo_json

TAREAS = [
    
]

def opcion_kanban(opcion):
    if opcion == 1:
        crear_tarea()
    elif opcion == 2:
        ver_tareas("pendientes")
        input("Presione enter para volver al menú principal")    
    elif opcion == 3:
        ver_tareas("completadas")
        input("Presione enter para volver al menú principal")    
    elif opcion == 4:
        ver_tareas()
        input("Presione enter para volver al menú principal")    
    elif opcion == 5:
        marcar_tarea_completada()
        input("Presione enter para volver al menú principal")    
    else:
        print("Opcion invalida")
    




def recarga_tareas():
    global TAREAS
    TAREAS = archivo_json("r")



def crear_tarea():
    idTarea = len(TAREAS) + 1
    
    while True:
        nombre_tarea = input("🎯 Escriba el nombre de la tarea max:30 caracteres: ")
        if len(nombre_tarea) > 30:
            print("El nombre de la tarea no debe sobrepasar los 30 caracteres")
            continue
        break
        
    while True:
        imprimir_categorias()
        try:
            categoria_tarea =  int(input("Selecciones una categoria del 1 al 3: "))
            if categoria_tarea < 1 or categoria_tarea > 3:
                print("La categoría seleccionada no es válida - Seleccione una opción entre 1 y 3")
                continue
            break
        except ValueError:
            print("La categoría seleccionada debe ser numérica - Seleccione una opción entre 1 y 3")
            continue
            
    while True:                   
        imprimir_prioridades()
        try:
            prioridad_tarea = int(input("Selecciones una prioridad del 1 al 3: "))
            if prioridad_tarea < 1 or prioridad_tarea > 3:
                print("La prioridad seleccionada no es válida - Seleccione una opción entre 1 y 3")
                continue
            break
        except ValueError:
            print("La prioridad seleccionada debe ser numérica - Seleccione una opción entre 1 y 3")
            continue
            
    TAREAS.append({
        "id":idTarea,
        "tarea":nombre_tarea,
        "categoria":categoria_tarea,
        "prioridad":prioridad_tarea,
        "completada":False
    })
    archivo_json("w", TAREAS)
    print("\n👌🏼 La tarea fue registrada exitosamente\n")
    input("Presione enter para volver al menú principal")
        

    
    

def ver_tareas(tipo_tarea="todas"):
    recarga_tareas()
    if tipo_tarea == "pendientes":
        tareas_pendietes = [tarea for tarea in TAREAS if tarea["completada"] == False]
        tareas_ordenadas = sorted(tareas_pendietes, key=lambda tarea: tarea["prioridad"]) #1=Alta, 2=Media, 3=Baja
        imprimir_tareas(tareas_ordenadas, "tareas pendientes")        
    elif tipo_tarea == "completadas":
        tareas_completadas = [tarea for tarea in TAREAS if tarea["completada"] == True]
        imprimir_tareas(tareas_completadas, "tareas completadas")
    else:  
        imprimir_tareas(TAREAS, "todas las tareas")
    
    
    

def marcar_tarea_completada():
    ver_tareas("pendientes")
    if len(TAREAS) > 0:
        while True:
            try:        
                id_tarea = int(input("Seleccione la tarea a marcar como completada: "))
                if id_tarea < 1 or id_tarea > len(TAREAS):
                    print("la tarea seleccionada no existe")
                    continue
                break
            except ValueError:
                print("La tarea seleccionada debe ser numérica")
                continue
        
        TAREAS[id_tarea-1]["completada"] = True
        tarea_seleccionada = [TAREAS[id_tarea-1]]
        archivo_json("w", TAREAS)
        imprimir_tareas(tarea_seleccionada, "tarea completada")
    


