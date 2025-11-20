import random

# Nombre del archivo que se va a leer
JUGADORES = ['Ana', 'Luis', 'Carlos', 'Marta']
TURNOS = 3
CATEGORIAS = {
    'Pylatino': 'pylatino.txt',
    'Frutas': 'frutas.txt',
    'Peliculas': 'peliculas.txt',
    'Marcas': 'marcas.txt',
    'Animales': 'animales.txt',
    'Países': 'países.txt',
    'Colores': 'colores.txt'
    }

def obtener_palabras_del_archivo(nombre_archivo):
    """
    Esta función ya está implementada para ti. Abre un archivo
    y almacena todas las líneas en una lista de strings.
    Retorna una lista con todas las líneas del archivo.
    """
    f = open(nombre_archivo, 'r', encoding='utf-8')
    lineas = []
    for linea in f:
        # elimina caracteres de espacio en blanco (\n) al inicio y final de la línea
        linea = linea.strip()
        # si la línea solo tenía espacios en blanco, se omite
        if linea != "":
            lineas.append(linea)
    return lineas

def turno(jugador, palabras):
    palabra_elegida = random.choice(palabras)
    input(f"Ahora es el turno de {jugador}. Presiona Enter para obtener la palabra.")
    print(f"La palabra de {jugador} es {palabra_elegida}")
    input("Presiona Enter para pasar a la siguiente persona.")
    print("\n")  # Limpia la pantalla simuladamente

def elegir_categoria():
    eleccion = ''
    while eleccion not in CATEGORIAS:
        print("Elige una categoría de las siguientes:")
        for categoria in CATEGORIAS:
            print(f"{categoria}")
        eleccion = input("¿Qué categoría te gustaría?: ")
        if eleccion in CATEGORIAS:
            print(f"Has elegido la categoría: {eleccion}")
        else:
            print("Categoría no válida. Intenta de nuevo.\n")
    return CATEGORIAS[eleccion]

def main():
    categoria_elegida = elegir_categoria()
    palabras = obtener_palabras_del_archivo(categoria_elegida)
    for turno_actual in range(TURNOS):
        print(f"\n--- Turno {turno_actual + 1} ---\n")
        for jugador in JUGADORES:
            turno(jugador, palabras)


if __name__ == '__main__':
    main()
