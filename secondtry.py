import matplotlib.pyplot as plt

def guardar_archivo(nombre_archivo, contenido, modo='a'):
    with open(nombre_archivo, modo, encoding='utf-8') as f:
        f.write(contenido + "\n")

def leer_archivo(nombre_archivo):
    try:
        with open(nombre_archivo, 'r', encoding='utf-8') as f:
            return [linea.strip() for linea in f]
    except FileNotFoundError:
        return []

# 1. Registro de la cadena correcta
def registrar_clave_maestra():
    while True:
        cadena = input("Ingrese la clave correcta (10 caracteres A, B, C o D): ").upper()
        if len(cadena) == 10 and all(c in "ABCD" for c in cadena):
            guardar_archivo("clave_maestra.txt", cadena, 'w')
            print("Clave maestra guardada.")
            break
        print("Error: La cadena debe tener 10 caracteres y solo ser A, B, C o D.")

# 2. Registro de Alumnos
def registrar_alumno():
    alumnos = leer_archivo("alumnos.txt")
    if len(alumnos) >= 30:
        print("Cupo máximo de 30 alumnos alcanzado.")
        return

    clave = input("Clave del alumno (4 caracteres): ")
    if len(clave) != 4 or any(linea.startswith(clave) for linea in alumnos):
        print("Error: Clave inválida o ya registrada.")
        return
    
    nombre = input("Nombre completo del alumno: ")
    guardar_archivo("alumnos.txt", f"{clave} {nombre}")
    print("Alumno registrado con éxito.")

# 3. Captura de Reactivos (Respuestas)
def capturar_respuestas():
    alumnos = leer_archivo("alumnos.txt")
    respuestas_existentes = leer_archivo("respuestas.txt")
    
    clave = input("Ingrese clave del alumno a calificar: ")
    # Validar que existe en alumnos y no ha respondido aún
    registro_alumno = next((linea for linea in alumnos if linea.startswith(clave)), None)
    
    if not registro_alumno:
        print("Error: El alumno no está registrado.")
        return
    if any(linea.startswith(clave) for linea in respuestas_existentes):
        print("Error: Este alumno ya tiene respuestas registradas.")
        return

    resp = input("Ingrese las 10 respuestas: ").upper()
    # Ajustar a 10 caracteres con '?' si es necesario
    resp = resp[:10].ljust(10, '?')
    
    guardar_archivo("respuestas.txt", f"{clave} {resp}")
    print(f"Respuestas guardadas: {resp}")

# 4. Calificar
def calificar_alumnos():
    clave_maestra = leer_archivo("clave_maestra.txt")
    if not clave_maestra: return
    correctas = clave_maestra[0]
    
    respuestas_alumnos = leer_archivo("respuestas.txt")
    with open("calificaciones.txt", "w", encoding='utf-8') as f:
        for linea in respuestas_alumnos:
            clave, resp = linea.split()
            aciertos = sum(1 for i in range(10) if resp[i] == correctas[i])
            f.write(f"{clave} {aciertos}\n")
    print("Proceso de calificación completado.")

# 5. Consultas y Gráficas
def obtener_datos_completos():
    alumnos = {linea[:4]: linea[5:] for linea in leer_archivo("alumnos.txt")}
    calif = {linea.split()[0]: int(linea.split()[1]) for linea in leer_archivo("calificaciones.txt")}
    
    unificados = []
    for clave, nombre in alumnos.items():
        if clave in calif:
            unificados.append({"clave": clave, "nombre": nombre, "puntos": calif[clave]})
    return unificados

def mostrar_consultas():
    datos = obtener_datos_completos()
    if not datos: 
        print("No hay datos para mostrar.")
        return

    print("\n--- RESULTADO GENERAL ---")
    for d in datos:
        print(f"{d['clave']} - {d['nombre']} - {d['puntos']}")

    # Mejores 3 (considerando empates)
    print("\n--- PRIMEROS LUGARES ---")
    datos_ordenados = sorted(datos, key=lambda x: x['puntos'], reverse=True)
    if datos_ordenados:
        top_scores = sorted(list(set(d['puntos'] for d in datos_ordenados)), reverse=True)[:3]
        for d in datos_ordenados:
            if d['puntos'] in top_scores:
                print(f"{d['clave']} - {d['nombre']} - {d['puntos']}")

    # Promedio
    promedio = sum(d['puntos'] for d in datos) / len(datos)
    print(f"\nPromedio general de aciertos: {promedio:.2f}")

def generar_graficas():
    datos = obtener_datos_completos()
    if not datos: return

    # Gráfica de todos los calificados
    nombres = [d['nombre'] for d in datos]
    puntos = [d['puntos'] for d in datos]

    plt.figure(figsize=(10, 5))
    plt.bar(nombres, puntos, color='skyblue')
    plt.axhline(sum(puntos)/len(puntos), color='red', linestyle='--', label='Promedio')
    plt.title("Rendimiento General de Estudiantes")
    plt.ylabel("Aciertos")
    plt.xticks(rotation=45)
    plt.legend()
    plt.tight_layout()
    plt.show()

# Menú Principal
def menu():
    while True:
        print("\n--- SISTEMA DE EVALUACIÓN UNACH ---")
        print("1. Registrar Clave Maestra")
        print("2. Registrar Alumno")
        print("3. Capturar Respuestas")
        print("4. Calificar")
        print("5. Consultas en Pantalla")
        print("6. Mostrar Gráficas")
        print("7. Salir")
        op = input("Seleccione una opción: ")
        
        if op == '1': registrar_clave_maestra()
        elif op == '2': registrar_alumno()
        elif op == '3': capturar_respuestas()
        elif op == '4': calificar_alumnos()
        elif op == '5': mostrar_consultas()
        elif op == '6': generar_graficas()
        elif op == '7': break

if __name__ == "__main__":
    menu()