informacion = []

def agregar_estudiante():
    while True:
        nombre = input("Ingrese el nombre del estudiante: \n")
        #.quitarle los espacios antes de verificar:
        if nombre.replace(" ", "").isalpha():
            break
        else:
            print("Solo puede ingresar letras, intentelo de nuevo.")
            
    while True:
        try:
            nota1 = float(input("Ingrese la nota 1: \n"))
            if nota1 <0 or nota1>5:
                print("Debe de ingresar una nota entre 0 y 5. ")
            else:
                break # ← el break va aquí, cuando la nota SÍ es válida, 
        except:
            print("Valor invalido, intente de nuevo. ")
            
    while True:
        try:
            nota2 = float(input("Ingrese la nota 2: \n"))
            if nota2 <0 or nota2>5:
                print("Debe de ingresar una nota entre 0 y 5. ")
            else:
                break # ← el break va aquí, cuando la nota SÍ es válida, 
        except:
            print("Valor invalido, intente de nuevo. ")
            
    while True:
        try:
            nota3 = float(input("Ingrese la nota 3: \n"))
            if nota3 <0 or nota3>5:
                print("Debe de ingresar una nota entre 0 y 5. ")
            else:
                break # ← el break va aquí, cuando la nota SÍ es válida, 
        except:
            print("Valor invalido, intente de nuevo. ")
            
    promedio = (nota1+nota2+nota3) / 3
    promedio = round(promedio, 2)
    estudiantes = {"nombre": nombre, "nota1": nota1, "nota2": nota2, "nota3": nota3, "promedio": promedio}
    informacion.append(estudiantes)
    
    print(f"El estudiante: {nombre} fue agregado correctamente.")
    
def mostrar_estudiante():
    if len(informacion) == 0:
        print("No hay ningun estudiante, agregue alguno.")
    else:
        for estudiante in informacion:
             print(f"Estudiante: {estudiante['nombre']} | Nota 1: {estudiante['nota1']} | Nota 2: {estudiante['nota2']} | Nota 3: {estudiante['nota3']} | Promedio: {estudiante['promedio']}")

def estadisticas_estudiante():
    if len(informacion) == 0:
        print("No hay ningun estudiante, agregue alguno.")
        return
    
    suma = 0
    
    for estudiante in informacion:
        suma = suma + estudiante['promedio']
        
    promedio_general = round(suma / len(informacion), 2)
    print(f"Promedio general: {promedio_general}")
    
    mejor = max(informacion, key=lambda e: e["promedio"])
    print(f"Mejor estudiante: {mejor['nombre']} con promedio: {mejor['promedio']}")
    
    peor = min(informacion, key=lambda e: e["promedio"])
    print(f"Peor estudiante: {peor['nombre']} con promedio: {peor['promedio']}")




#mostrar menu 
while True:
        print("=====Menu estudiantil=====")
        print("1. Registrar estudiante")
        print("2. Ver todos los estudiantes ")
        print("3. Ver estadisticas")
        print("4. Salir")
        
        opcion = input("Ingrese una opcion: \n")
        
        if opcion == "1":
            agregar_estudiante()
        elif opcion == "2":
            mostrar_estudiante()
        elif opcion == "3":
            estadisticas_estudiante()
        elif opcion == "4":
            print("Saliste, vuelve pronto!")
            break
        else:
            print("opcion invalida, intente de nuevo")