import pandas as pd
import os

# Cargar datos
archivo = "datos_rendimiento_universidad.csv"

if not os.path.exists(archivo):
    print("Error: No se encontró el archivo CSV.")
    exit()

df = pd.read_csv(archivo)

# Configuración
UMBRAL_REPROBACION = 6  # Ajustable según sistema (6 o 70 dependiendo escala)

def materias_mayor_reprobacion():
    print("\n--- Materias con Mayor Índice de Reprobación ---")
    
    reprobados = df[df['calificacion'] < UMBRAL_REPROBACION]
    
    total_por_materia = df.groupby('materia')['calificacion'].count()
    reprobados_por_materia = reprobados.groupby('materia')['calificacion'].count()
    
    indice_reprobacion = (reprobados_por_materia / total_por_materia) * 100
    indice_reprobacion = indice_reprobacion.sort_values(ascending=False)
    
    print(indice_reprobacion.fillna(0))


def carreras_con_mayor_promedio():
    print("\n--- Carreras con Mayor Promedio ---")
    
    promedio_carrera = df.groupby('carrera')['calificacion'].mean()
    promedio_carrera = promedio_carrera.sort_values(ascending=False)
    
    print(promedio_carrera)


def tendencias_por_semestre():
    print("\n--- Tendencias por Semestre ---")
    
    promedio_semestre = df.groupby('semestre')['calificacion'].mean()
    promedio_semestre = promedio_semestre.sort_index()
    
    print(promedio_semestre)


def detectar_riesgo_academico():
    print("\n--- Estudiantes en Riesgo Académico ---")
    
    promedio_estudiante = df.groupby('id_estudiante')['calificacion'].mean()
    
    riesgo = promedio_estudiante[promedio_estudiante < UMBRAL_REPROBACION]
    
    if riesgo.empty:
        print("No se detectaron estudiantes en riesgo.")
    else:
        print(riesgo.sort_values())


def menu():
    while True:
        print("\n==============================")
        print(" ANALISIS DE RENDIMIENTO")
        print("==============================")
        print("1. Materias con mayor reprobación")
        print("2. Carreras con mayor promedio")
        print("3. Tendencias por semestre")
        print("4. Detectar riesgo académico")
        print("5. Salir")
        
        opcion = input("Selecciona una opción: ")
        
        if opcion == "1":
            materias_mayor_reprobacion()
        elif opcion == "2":
            carreras_con_mayor_promedio()
        elif opcion == "3":
            tendencias_por_semestre()
        elif opcion == "4":
            detectar_riesgo_academico()
        elif opcion == "5":
            print("Saliendo del sistema...")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    menu()