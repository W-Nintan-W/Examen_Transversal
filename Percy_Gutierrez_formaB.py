
def validar_texto(texto):

    if texto.strip()== "":
        return False
    return True



def validar_clasificacion(clasificacion):
    if clasificacion.upper() in ["A", "B", "C"]:
        return True
    return False



def validar_precio(precio):
    if precio > 0:
        return True
    return False

def validar_cupos(cupos):
    if cupos >= 0:
        return True
    return False

def validar_duracion(duracion):

    if duracion > 0:
        return True
    return False

def validar_es_3d(opcion):
    if opcion.lower() in ["s", "n"]:
        return True
    return False



#separar...............................................................

def leer_opcion():
    try:
        print("Ingrese una opción:")
        opcion = int(input())
        if 1 <= opcion <= 6:
            return opcion
        else:
            print("Debe seleccionar una opción válida.")
            return
    except ValueError:
        print("Error: Debe ingresar un numero entero.")
        return

def buscar_cod(diccionario_datos, codigo):
    for k in diccionario_datos.keys():
        if k.upper() == codigo.upper():
            return True
    return False

def cupos_genero(peliculas_dict, cartelera_dict, genero_buscar):
    total_cupos = 0
    encontrado = False
    
    for codigo in peliculas_dict:
        datos_pelicula = peliculas_dict[codigo]
        if datos_pelicula[1].lower() == genero_buscar.lower():
            encontrado = True
            if codigo in cartelera_dict:
                total_cupos += cartelera_dict[codigo][1]
                
    if encontrado:
        print(f"El total disponible de cupos es: {total_cupos}")
    else:
        print(f"No hay peliculas disponibles en ese genero. {genero_buscar}.")

def busqueda_precio(peliculas_dict, cartelera_dict, p_min, p_max):
    resultados = []
    
    for codigo in cartelera_dict:
        datos_cartelera = cartelera_dict[codigo]
        precio = datos_cartelera[0]
        cupos = datos_cartelera[1]
        
        if p_min <= precio <= p_max and cupos > 0:
            if codigo in peliculas_dict:
                titulo_pelicula = peliculas_dict[codigo][0]
                texto_formato = f"{titulo_pelicula} - {codigo}"
                resultados.append(texto_formato)


#para el orden alfabetico              
    if len(resultados) > 0:
        resultados.sort()
        print(f"Las peliculas  encontradas son: {resultados}")
    else:
        print("No hay peliculas en ese rango de precios")

def actualizar_precio(cartelera_dict, codigo, nuevo_precio):
    if buscar_cod(cartelera_dict, codigo):
        for k in cartelera_dict.keys():
            if k.upper() == codigo.upper():
                cartelera_dict[k][0] = nuevo_precio
                return True
    return False

def agregar_pelicula(peliculas_dict, cartelera_dict, codigo, lista_datos_pelicula, lista_datos_cartelera):
    if not buscar_cod(peliculas_dict, codigo):
        codigo_real = codigo.upper()
        peliculas_dict[codigo_real] = lista_datos_pelicula
        cartelera_dict[codigo_real] = lista_datos_cartelera
        return True
    return False

def eliminar_pelicula(peliculas_dict, cartelera_dict, codigo):
    if buscar_cod(peliculas_dict, codigo):
        codigo_real = None
        for k in peliculas_dict.keys():
            if k.upper() == codigo.upper():
                codigo_real = k
                break
        if codigo_real:
            del peliculas_dict[codigo_real]
            del cartelera_dict[codigo_real]
            return True
    return False


#Diccionearios con las peliculas
peliculas = {
    'P101': ['Luz de Otoño', 'drama', 110, 'B', 'Español', False],
    'P102': ['Noche Neón', 'acción', 125, 'C', 'Ingles', True],
    'P103': ['Planeta Agua', 'documental', 90, 'A', 'Español', False],
    'P104': ['Risa Total', 'comedia', 105, 'A', 'Español', True],
    'P105': ['Código Zero', 'thriller', 118, 'C', 'Ingles', True],
    'P106': ['Viaje Lunar', 'ciencia ficción', 132, 'B', 'Ingles', False]}

cartelera = {
    'P101': [5990, 40],
    'P102': [7990, 0],
    'P103': [4990, 25],
    'P104': [6990, 12],
    'P105': [8990, 8],
    'P106': [7490, 3]}

activo = True
while activo:
    print("\n========== MENÚ PRINCIPAL ==========")
    print("1. Cupos por género")
    print("2. Búsqueda de películas por rango de precio")
    print("3. Actualizar precio de película")
    print("4. Agregar película")
    print("5. Eliminar película")
    print("6. Salir")
    print("=====================================")
    
    opcion = leer_opcion()
    
    if opcion is None:
        continue
        
    if opcion == 1:
        print("Ingrese género a consultar:")
        genero = input()
        cupos_genero(peliculas, cartelera, genero)
        
    elif opcion == 2:
        try:
            print("Ingrese precio mínimo:")
            p_min = int(input())
            print("Ingrese precio máximo:")
            p_max = int(input())
            if p_min<0 or p_max<0:
                print("Debe ingresar valor positivo.")
            elif p_min>=p_max:
                print("Error: El precio inimo no puede ser mayor o igual al maximo.")
            else:
                busqueda_precio(peliculas, cartelera, p_min, p_max)
        except ValueError:
            print("Debe ingresar valores enteros")
    elif opcion==3:
        bucle_actualizar=True
        while bucle_actualizar:
            print("Ingrese el codigo de la pelicula: ")
            codigo=input()
            try:
                print("Ingrese un precio nuevo: ")
                nuevo_precio= int(input())
                if not validar_precio(nuevo_precio):
                    print("ERror: El precio debe ser entero y positivo mayor que cero.")
                    continue
                if actualizar_precio(cartelera, codigo, nuevo_precio):
                    print("Precio actualizado")
                else:
                    print("El código no existe")
                    
            except ValueError:
                print("Error: El precio debe ser un entero válido.")
            print("¿Desea actualizar otro precio (s/n)?:")
            resp = input()
            if resp.lower() != "s":
                bucle_actualizar = False
                
    elif opcion == 4:
        print("\n--- Registro de Nueva Película ---")
        print("Ingrese código de película:")
        codigo = input()
        
        if buscar_cod(peliculas, codigo):
            print("El código ya existe")
            continue
            
        print("Ingrese título:")
        titulo = input()
        print("Ingrese género:")
        genero = input()

        try:
            print("Ingrese duración (minutos):")
            duracion = int(input())
            print("Ingrese la clasificación (A-B-C):")
            clasificacion = input()
            print("Ingrese el idioma:")
            idioma = input()
            print("¿Es 3D? (s/n):")
            es_3d_str = input()
            print("Ingrese precio:")
            precio = int(input())
            print("Ingrese cupos:")
            cupos = int(input())
        except ValueError:
            print("Error: Debe ingresar un numero entero valido.")
            continue
        if not validar_texto(titulo) or not validar_texto(genero) or not validar_texto(idioma):
            print("Error: Su input no puede quedar vacio.")
        elif not validar_duracion(duracion):
            print("Error: La duración debe ser mayor a 0.")
        elif not validar_clasificacion(clasificacion):
            print("Error: La clasificación debe ser A, B o C.")
        elif not validar_es_3d(es_3d_str):
            print("Errorr: Para 3D debe ingresar s o n(si o no).")
        elif not validar_precio(precio):
            print("Error: El precio debe ser mayor a 0.")
        elif not validar_cupos(cupos):
            print("Error: Los cupos no pueden ser un numero negativo.")
        else:
            es_3d_bool = True if es_3d_str.lower() == "s" else False
            
            lista_datos_p = [titulo, genero, duracion, clasificacion.upper(), idioma, es_3d_bool]
            lista_datos_c = [precio, cupos]
            
            if agregar_pelicula(peliculas, cartelera, codigo, lista_datos_p, lista_datos_c):
                print("Película agregada")
            else:
                print("El código ya existe")
                
    elif opcion == 5:
        print("Ingrese código el de la pelicula:")
        codigo = input()
    
        if eliminar_pelicula(peliculas, cartelera, codigo):
            print("Película eliminada")
        else:
            print("El código no existe")
        
    elif opcion == 6:
            print("Programa finalizado.")
            activo = False
