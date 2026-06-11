from modulos.ui import mostrar_menu, seleccionar_opcion
from modulos.sistema import opcion_kanban, recarga_tareas

recarga_tareas()

while True:
    mostrar_menu()
    opcion = seleccionar_opcion()
    
    if opcion == -1:
        continue
    if opcion == 0:
        break
    
    opcion_kanban(opcion)
    
