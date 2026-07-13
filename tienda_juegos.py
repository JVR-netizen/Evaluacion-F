juegos = {
    "G001": ["Eclipse Runner", "PC", "accion", "T", True, "NovaStudio"],
    "G002": ["Puzzle Atlas", "Switch", "puzzle", "E", False, "BrightWorks"],
    "G003": ["Sky Legends", "PS5", "aventura", "T", True, "OrionGames"],
    "G004": ["Racing Pulse", "PC", "Carreras", "E", True, "VelocityLab"],
    "G005": ["Mystic Farm", "Switch", "Simulacion", "E", False, "GreenSeed"],
    "G006": ["Shadow Tactics", "Xbox", "estrategia", "M", False, "IronGate"],
}

inventario = {
    "G001": [9990, 7],
    "G002": [19990, 0],
    "G003": [42990, 3],
    "G004": [14990, 5],
    "G005": [17990, 9],
    "G006": [39990, 2],
}

#validaciones

def validar_codigo(codigo):
    codigo = codigo.upper()
    if codigo.strip() == "":
        return False
    if codigo in juegos:
        return True
    
def validar_texto(texto):
    if texto.strip() == "":
        return False
    return True

def validar_clasificacion(clasificacion):
    if clasificacion.upper() in ["E", "T", "M"]:
        return True
    return False

def validar_multiplayer(multiplayer):
    if multiplayer.lower() == "s" or multiplayer.lower() == "n":
        return True
    return False

def validar_precio(precio):
    if precio > 0:
        return True
    return False

def validar_stock(stock):
    if stock >= 0:
        return True
    return False

#opcion1

def stock_plataforma(plataforma):
    total = 0

    for codigo in juegos:
        if juegos[codigo][1].lower() == plataforma.lower():
            total += inventario[codigo][1]
    
    print("El total de stock disponible es: ", total)

#opcion2

def busqueda_precio(p_min, p_max):

    lista = []

    for codigo in inventario:

        precio = inventario[codigo][0]
        stock = inventario[codigo][1]

        if precio >= p_min and precio <= p_max and stock > 0:
            titulo = juegos[codigo][0]
            lista.append(f"{titulo}-{codigo}")

    if len(lista) == 0:
        print("No hay juegos en ese rango de precio")
    else:
        lista.sort()
        print("Los juegos encontrados son: ", lista)

#opcion3

def actualizar_precio(codigo, nuevo_precio):
    
    codigo = codigo.upper()

    if codigo in inventario:
        inventario[codigo][0] = nuevo_precio
        return True 
    else: 
        return False
    
#opcion4

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):

    codigo = codigo.upper()

    if codigo in juegos:
        return False
    
    juegos[codigo] = [
        titulo,
        plataforma,
        genero,
        clasificacion.upper(),
        multiplayer,
        editor,
    ]

    inventario[codigo] = [precio, stock]

    return True

#opcion5

def eliminar_juego(codigo):

    codigo = codigo.upper()

    if codigo in juegos:

        del juegos[codigo]
        del inventario[codigo]

        return True
    else:
        return False
    
#opcion6

while True:

    print("\n=======MENU PRINCIPAL=======")
    print("1. Stock por plataforma")
    print("2. Busqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    print("==============================")

    opcion = input("Ingrese opcion: ")

    if opcion == "1":
        
        plataforma = input("Ingrese plataforma a consultar: ")
        stock_plataforma(plataforma)

    elif opcion == "2":

        while True:

            try:
                minimo = int(input("Ingrese precio minimo: "))
                maximo = int(input("Ingrese precio maximo: "))
                break
            except:
                print("Debe ingresar valores enteros")

        busqueda_precio(minimo, maximo)

    elif opcion == "3":

        while True:

            codigo = input("Ingrese codigo del juego: ").upper()
            nuevo = int(input("Ingrese nuevo precio: "))

            if actualizar_precio(codigo, nuevo):
                print("PRecio actualizado")
            else:
                print("El codigo no existe")

            seguir = input("¿Desea actualizar otro precio (s/n)?: ")

            if seguir.lower() == "n":
                break
    
    elif opcion == "4":

        codigo = input("Ingrese codigo: ").upper()

        if not validar_codigo(codigo):
            print("Codigo invalido")
            continue

        titulo = input("Ingrese titulo: ")

        if not validar_texto(titulo):
            print("Titulo invalido")
            continue

        plataforma = input("Ingrese plataforma: ")

        if not validar_texto(plataforma):
            print("Plataforma invalida")
            continue

        genero = input("Ingrese genero: ")

        if not validar_texto(genero):
            print("Genero invalido")
            continue

        clasificacion = input("Ingresa clasificacion: ")

        if not validar_clasificacion(clasificacion):
            print("Clasificacion invalida")
            continue

        multiplayer = input("¿Es multiplayer? (s/n): ")

        if not validar_multiplayer(multiplayer):
            print("Dato invalido")
            continue

        editor = input("Ingrese editor: ")

        if not validar_texto(editor):
            print("Editor invalido")
            continue

        precio = int(input("Ingrese precio: "))

        if not validar_precio(precio):
            print("Precio invalido")
            continue

        stock = int(input("Ingrese stock: "))

        if not validar_stock(stock):
            print("Stock invalido")
            continue

        multiplayer = True if multiplayer.lower() == "s" else False

        if agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):

            print("Juego agregado")

        else:
            print("El codigo ya existe")

    elif opcion == "5":

        codigo = input("Ingrese codigo del juego: ").upper()

        if eliminar_juego(codigo):
            print("Juego eliminado")
        else:
            print("El codigo no existe")

    elif opcion == "6":

        print("Programa finalizado.")
        break

    else:
        print("Debe seleccionar una opcion valida")
