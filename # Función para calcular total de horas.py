# Función para calcular total de horas y clasificación
def calcular_horas(horas):
    total = sum(horas)
    
    if total > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario Estándar"
    
    return total, clasificacion


# Matriz: [Nombre, Lunes, Martes, Miércoles, Jueves, Viernes]
recursos = [
    ["Juan", 8, 9, 8, 10, 9],
    ["María", 7, 8, 7, 8, 7],
    ["Carlos", 9, 10, 9, 9, 10],
    ["Ana", 6, 7, 6, 7, 6]
]


# Recorrer la matriz
for recurso in recursos:
    nombre = recurso[0]
    horas = recurso[1:]
    
    total, clasificacion = calcular_horas(horas)
    
    print("Recurso:", nombre)
    print("Total horas:", total)
    print("Clasificación:", clasificacion)
    print("--------------------------")