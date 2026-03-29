# CALCULADORA DE PROMEDIOS ESCOLARES
print("Bienvenido a la Calculadora de Promedios")

estudiantes = []
materias_globales = []

def mostrar_menu():
    print("\n" + "="*50)
    print("CALCULADORA DE PROMEDIOS ESCOLARES")
    print("="*50)
    print("1. Configurar Materias del Curso")
    print("2. Agregar Estudiante y Calificaciones")
    print("3. Calcular Promedio de un Estudiante")
    print("4. Mostrar Todos los Estudiantes")
    print("5. Salir")
    print("="*50)

def configurar_materias():
    global materias_globales
    print("\n--- CONFIGURACION DE MATERIAS ---")
    
    while True:
        try:
            num_materias = int(input("Cuantas materias tiene el curso? (1-10): "))
            if num_materias < 1 or num_materias > 10:
                print("Debe ingresar entre 1 y 10 materias")
                continue
            break
        except ValueError:
            print("Por favor ingrese un numero valido")
    
    materias_globales = []
    for i in range(num_materias):
        materia = input(f"Ingrese el nombre de la materia {i+1}: ")
        materias_globales.append(materia)
    
    print(f"\nSe configuraron {len(materias_globales)} materias correctamente")

def agregar_estudiante():
    if len(materias_globales) == 0:
        print("Primero debe configurar las materias del curso")
        return
    
    print("\n--- AGREGAR ESTUDIANTE ---")
    nombre = input("Ingrese el nombre del estudiante: ")
    calificaciones = {}
    
    print(f"\nIngrese las calificaciones de {nombre}:")
    for materia in materias_globales:
        while True:
            try:
                nota = float(input(f"  {materia}: "))
                if nota < 0 or nota > 5:
                    print("    La calificacion debe estar entre 0 y 5")
                    continue
                calificaciones[materia] = nota
                break
            except ValueError:
                print("    Por favor ingrese un numero valido")
    
    estudiante = {
        "nombre": nombre,
        "calificaciones": calificaciones
    }
    
    estudiantes.append(estudiante)
    print(f"\nEstudiante {nombre} agregado exitosamente")

def calcular_promedio(calificaciones):
    if len(calificaciones) == 0:
        return 0
    suma = sum(calificaciones.values())
    promedio = suma / len(calificaciones)
    return promedio

def calcular_promedio_estudiante():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    
    print("\n--- CALCULAR PROMEDIO DE ESTUDIANTE ---")
    print("\nEstudiantes registrados:")
    for i, estudiante in enumerate(estudiantes):
        print(f"{i+1}. {estudiante['nombre']}")
    
    try:
        opcion = int(input("\nSeleccione el numero del estudiante: ")) - 1
        if opcion < 0 or opcion >= len(estudiantes):
            print("Opcion invalida")
            return
        
        estudiante = estudiantes[opcion]
        promedio = calcular_promedio(estudiante['calificaciones'])
        
        print(f"\n--- REPORTE DE {estudiante['nombre'].upper()} ---")
        print("\nCalificaciones:")
        for materia, nota in estudiante['calificaciones'].items():
            print(f"  {materia}: {nota:.2f}")
        
        print(f"\nPROMEDIO: {promedio:.2f}")
        
        if promedio >= 4.5:
            estado = "EXCELENTE"
        elif promedio >= 4.0:
            estado = "SOBRESALIENTE"
        elif promedio >= 3.5:
            estado = "BUENO"
        elif promedio >= 3.0:
            estado = "APROBADO"
        else:
            estado = "REPROBADO"
        
        print(f"Estado: {estado}")
        
    except ValueError:
        print("Por favor ingrese un numero valido")

def mostrar_todos_estudiantes():
    if len(estudiantes) == 0:
        print("No hay estudiantes registrados")
        return
    
    print("\n" + "="*60)
    print("LISTA COMPLETA DE ESTUDIANTES")
    print("="*60)
    
    for i, estudiante in enumerate(estudiantes):
        promedio = calcular_promedio(estudiante['calificaciones'])
        print(f"\n{i+1}. {estudiante['nombre']}")
        print("   Calificaciones:")
        for materia, nota in estudiante['calificaciones'].items():
            print(f"      {materia}: {nota:.2f}")
        print(f"   Promedio: {promedio:.2f}")

def main():
    print("\nBienvenido a la Calculadora de Promedios Escolares!")
    
    while True:
        mostrar_menu()
        try:
            opcion = input("\nSeleccione una opcion (1-5): ")
            
            if opcion == "1":
                configurar_materias()
            elif opcion == "2":
                agregar_estudiante()
            elif opcion == "3":
                calcular_promedio_estudiante()
            elif opcion == "4":
                mostrar_todos_estudiantes()
            elif opcion == "5":
                print("\nGracias por usar la Calculadora de Promedios!")
                break
            else:
                print("Opcion invalida")
        except KeyboardInterrupt:
            print("\n\nPrograma terminado")
            break

if __name__ == "__main__":
    main()
