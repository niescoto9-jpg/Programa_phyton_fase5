# =========================================
# Programa: Clasificación de compromiso
# Autor: Nicolas Colorado
# Grupo: 213022_780
# =========================================

# Matriz de datos
# [ID Cliente, Duración(segundos), Clics]

sesiones = [
    [101, 250, 12],
    [102, 45, 2],
    [103, 120, 5],
    [104, 300, 15],
    [105, 80, 1]
]

# Función para clasificar compromiso
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Mostrar informe
print("===================================")
print(       "INFORME DE COMPROMISO")
print("===================================")

for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    clasificacion = clasificar_compromiso(duracion, clics)

    print("Cliente:", id_cliente)
    print("Duración:", duracion, "segundos")
    print("Clics:", clics)
    print("Clasificación:", clasificacion)
    print("-----------------------------------")