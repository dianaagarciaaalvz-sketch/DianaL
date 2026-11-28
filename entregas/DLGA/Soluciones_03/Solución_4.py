for alumno in range(1, 6):
    print("\nAlumno:", alumno)

    suma = 0

    for calificacion in range(1, 4):
        nota = float(input("Ingresa una calificación: "))
        suma += nota

    promedio = suma / 3

    print("Promedio del alumno", alumno, ":", promedio)