estudiantes = []  
def agregar_estudiante():
    nombre = input("Ingrese el nombre del estudiante: ")
    while True:
        try:
            edad = int(input("Ingrese la edad del estudiante: "))
            break
        except ValueError:
            print("Edad inválida. Debe ser un número entero.")
    while True:
        try:
            promedio = float(input("Ingrese el promedio del estudiante: "))
            break
        except ValueError:
            print("Promedio inválido. Debe ser un número decimal.")
    estudiante = {
        'nombre': nombre,
        'edad': edad,
        'promedio': promedio
    }
    estudiantes.append(estudiante)
    print("Estudiante agregado exitosamente.")
def mostrar_estudiantes():
    if not estudiantes:
        print("No hay estudiantes registrados.")
    else:
        print("Lista de estudiantes:")
        for i, est in enumerate(estudiantes, start=1):
            print(f"{i}. Nombre: {est['nombre']}, Edad: {est['edad']}, Promedio: {est['promedio']}")
def mostrar_mejor_promedio():
    if not estudiantes:
        print("No hay estudiantes registrados.")
    else:
        mejor = max(estudiantes, key=lambda x: x['promedio'])
        print(f"Estudiante con mejor promedio: Nombre: {mejor['nombre']}, Edad: {mejor['edad']}, Promedio: {mejor['promedio']}")
def buscar_por_nombre():
    nombre = input("Ingrese el nombre a buscar: ")
    encontrados = [est for est in estudiantes if est['nombre'].lower() == nombre.lower()]
    if encontrados:
        for est in encontrados:
            print(f"Encontrado: Nombre: {est['nombre']}, Edad: {est['edad']}, Promedio: {est['promedio']}")
    else:
        print("Estudiante no encontrado.")
def eliminar_por_nombre():
    nombre = input("Ingrese el nombre a eliminar: ")
    for est in estudiantes:
        if est['nombre'].lower() == nombre.lower():
            estudiantes.remove(est)
            print("Estudiante eliminado exitosamente.")
            return
    print("Estudiante no encontrado.")
def menu():
    while True:
        print("\nMenú de opciones:")
        print("1. Agregar estudiante")
        print("2. Mostrar estudiantes")
        print("3. Mostrar estudiante con mejor promedio")
        print("4. Buscar por nombre")
        print("5. Eliminar por nombre")
        print("6. Salir")
        opcion = input("Seleccione una opción (1-6): ")
        if opcion == '1':
            agregar_estudiante()
        elif opcion == '2':
            mostrar_estudiantes()
        elif opcion == '3':
            mostrar_mejor_promedio()
        elif opcion == '4':
            buscar_por_nombre()
        elif opcion == '5':
            eliminar_por_nombre()
        elif opcion == '6':
            print("Saliendo del programa.")
            break
        else:
            print("Opción inválida. Intente de nuevo.")
menu()
