import json

def convertir_categoria(id_categoria):
    if id_categoria == 1:
        return "📚Estudio"
    elif id_categoria == 2:
        return "🧰Trabajo"
    elif id_categoria == 3:
        return "🩺Salud"
    else:
        return "---"
    
    
def convertir_prioridad(prioridad):
    if prioridad == 1:
        return "🔴Alta"
    elif prioridad == 2:
        return "🟡Media"
    elif prioridad == 3:
        return "🟢Baja"
    else:
        return "---"
    
    
def convertir_completada(completada):
    if completada == 1:
        return "✔"
    else:
        return "❌"
    
    
def imprimir_tareas(tareas, titulo):
    if len(tareas) != 0:    
        print("\n")
        print(f"{titulo.upper():^75}")
        imprimir_linea(2)
        print(f"{'ID':<3} | {'TAREA':<30} | {'CATEGORÍA':<12} | {'PRIORIDAD':<12} | {'COMPLETADA':<12}")
        imprimir_linea()
        for tarea in tareas:
            print(f"{tarea['id']:<3} | {tarea['tarea'].title():<30} | {convertir_categoria(tarea['categoria']):<12}| {convertir_prioridad(tarea['prioridad']):<12}| {convertir_completada(tarea['completada']):<12}")
            imprimir_linea()
        print("\n")
    else:
        print("\n")
        imprimir_linea(2)
        print(f"{'NO EXISTEN ' + titulo.upper():^75}")
        imprimir_linea(2)
        
    
    
def imprimir_categorias():
    print("\n🔹 CATEGORIAS")
    print("1. 📚Estudio | 2. 🧰Trabajo | 3. 🩺Salud")
    
    
def imprimir_prioridades():
    print("\n🕐 PRIORIDAD")
    print("1. 🔴Alta | 2. 🟡Media | 3. 🟢Baja")
    
    
def imprimir_linea(linea=1):
    if linea == 1:
        print("-------------------------------------------------------------------------------")
    else:
        print("===============================================================================")
        
           
def archivo_json(operacion="r", data=[]):
    ruta = "data/tareas.json"            
    with open(ruta, operacion, encoding="UTF-8") as archivo:    
        if operacion == "r":
            data = json.load(archivo)
            return data
        elif operacion == "w":
            json.dump(data, archivo, indent=4, ensure_ascii=False)
            return "ok"
    
        