
juegos = {
    'G001': ['GTA5', 'PC', 'Mundo Abierto', 'M', True, 'Rockstar Games'],
    'G002': ['Red dead dedemption', 'PC', 'aventura', 'M', False, 'Rockstar Games'],
    'G003': ['Mario Kart', 'Switch', 'carreras', 'E', True, 'Nintendo'],
    'G004': ['Devour', 'PC', 'Terror', 'M', True, 'Straight Back Games'],
    'G005': ['left 4 dead', 'PC', 'Terror', 'T', True, 'Valve'],
    'G006': ['forza horizon 6', 'Xbox', 'carreras', 'T', True, 'Playground Games']
}

inventario = {
    'G001': [19990, 7],
    'G002': [19990, 3],
    'G003': [42990, 3],
    'G004': [5990, 5],
    'G005': [4990, 9],
    'G006': [39990, 2]
}


def buscar_codigo(codigo, juegos):
    if not codigo:
        return None
    codigo_up = codigo.strip().upper()
    for k in juegos.keys():
        if k.upper() == codigo_up:
            return k
    return None


def stock_plataforma(plataforma, juegos, inventario):
    plataforma_lower = plataforma.strip().lower()
    total_stock = 0
    
    for cod, datos in juegos.items():
        
        if datos[1].lower() == plataforma_lower:
            if cod in inventario:
                total_stock += inventario[cod][1] 
                
    print(f"Total de unidades disponibles para la plataforma '{plataforma}': {total_stock}")

def busqueda_precio(p_min, p_max, juegos, inventario):
    resultados = []
    
    for cod, datos_inv in inventario.items():
        precio = datos_inv[0]
        stock = datos_inv[1]
        
        if p_min <= precio <= p_max and stock > 0:
            if cod in juegos:
                titulo = juegos[cod][0]
                resultados.append(f"{titulo}--{cod}")
                
    if not resultados:
        print("No hay juegos en ese rango de precios.")
    else:
        
        resultados.sort()
        print("Juegos encontrados en el rango:")
        for res in resultados:
            print(res)

def actualizar_precio(codigo, nuevo_precio, juegos, inventario):
    cod_valido = buscar_codigo(codigo, juegos)
    if cod_valido is None:
        return False
    
    inventario[cod_valido][0] = nuevo_precio
    return True

def eliminar_juego(codigo, juegos, inventario):
    cod_valido = buscar_codigo(codigo, juegos)
    if cod_valido is None:
        return False
    
    del juegos[cod_valido]
    del inventario[cod_valido]
    return True


def validar_codigo(codigo, juegos):
    if not codigo or codigo.strip() == "":
        return False
    
    if buscar_codigo(codigo, juegos) is not None:
        return False
    return True

def validar_titulo(titulo):
    return bool(titulo and titulo.strip() != "")

def validar_plataforma(plataforma):
    return bool(plataforma and plataforma.strip() != "")

def validar_genero(genero):
    return bool(genero and genero.strip() != "")

def validar_clasificacion(clasificacion):
    return clasificacion in ['E', 'T', 'M']

def validar_multiplayer(multiplayer):
    return multiplayer in ['s', 'n']

def validar_editor(editor):
    return bool(editor and editor.strip() != "")

def validar_precio(precio):
    try:
        val = int(precio)
        return val > 0
    except ValueError:
        return False

def validar_stock(stock):
    try:
        val = int(stock)
        return val >= 0
    except ValueError:
        return False

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock, juegos, inventario):
    
    if buscar_codigo(codigo, juegos) is not None:
        return False
    
    
    cod_key = codigo.strip().upper()
    
    
    bool_multi = True if multiplayer == 's' else False
    juegos[cod_key] = [titulo.strip(), plataforma.strip(), genero.strip(), clasificacion, bool_multi, editor.strip()]
    
    
    inventario[cod_key] = [int(precio), int(stock)]
    return True


def menu_principal():
    while True:
        print("========== MENÚ PRINCIPAL ==========")
        print("1. Stock por plataforma")
        print("2. Búsqueda de juegos por rango de precio")
        print("3. Actualizar precio de juego")
        print("4. Agregar juego")
        print("5. Eliminar juego")
        print("6. Salir")
        print("=====================================")
        
        opcion = input("Seleccione una opción: ").strip()
        
        if opcion == "1":
            plat = input("Ingrese el nombre de la plataforma: ")
            stock_plataforma(plat, juegos, inventario)
            
        elif opcion == "2":
            while True:
                try:
                    p_min = int(input("Ingrese precio mínimo: "))
                    p_max = int(input("Ingrese precio máximo: "))
                    
                    if p_min >= 0 and p_max >= 0 and p_min < p_max:
                        busqueda_precio(p_min, p_max, juegos, inventario)
                        break
                    else:
                        print("Debe ingresar numeros enteros (mínimo menor que máximo y ambos >= 0).")
                except ValueError:
                    print("Debe ingresar numeros enteros")
                    
        elif opcion == "3":
            while True:
                cod = input("Ingrese el código del juego: ")
                try:
                    n_precio = int(input("Ingrese el nuevo precio: "))
                    if n_precio > 0:
                        exito = actualizar_precio(cod, n_precio, juegos, inventario)
                        if exito:
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    else:
                        print("El precio debe ser un entero positivo.")
                except ValueError:
                    print("Debe ingresar un valor entero para el precio.")
                
                resp = input("¿Desea actualizar otro precio (s/n)?: ").strip().lower()
                if resp == "n":
                    break
                    
        elif opcion == "4":
            print("--- Registrar nuevo juego ---")
            cod = input("Código: ")
            if not validar_codigo(cod, juegos):
                print("Error: El código está vacío o ya existe en el sistema.")
                continue
                
            tit = input("Título: ")
            if not validar_titulo(tit):
                print("Error: El título no puede estar vacío.")
                continue
                
            plat = input("Plataforma: ")
            if not validar_plataforma(plat):
                print("Error: La plataforma no puede estar vacía.")
                continue
                
            gen = input("Género: ")
            if not validar_genero(gen):
                print("Error: El género no puede estar vacío.")
                continue
                
            clas = input("Clasificación (E, T, M): ").strip().upper()
            if not validar_clasificacion(clas):
                print("Error: La clasificación debe ser exactamente 'E', 'T' o 'M'.")
                continue
                
            mult = input("¿Es multiplayer? (s/n): ").strip().lower()
            if not validar_multiplayer(mult):
                print("Error: Debe ingresar 's' o 'n'.")
                continue
                
            edit = input("Editor: ")
            if not validar_editor(edit):
                print("Error: El editor no puede estar vacío.")
                continue
                
            prec = input("Precio: ")
            if not validar_precio(prec):
                print("Error: El precio debe ser un número entero mayor que cero.")
                continue
                
            stk = input("Stock: ")
            if not validar_stock(stk):
                print("Error: El stock debe ser un número entero mayor o igual a cero.")
                continue
            
            
            agregado = agregar_juego(cod, tit, plat, gen, clas, mult, edit, prec, stk, juegos, inventario)
            if agregado:
                print("Juego agregado")
            else:
                print("El código ya existe")
                
        elif opcion == '5':
            cod = input("Ingrese el código del juego que desea eliminar: ")
            exito = eliminar_juego(cod, juegos, inventario)
            if exito:
                print("Juego eliminado")
            else:
                print("El código no existe")
                
        elif opcion == '6':
            print("Programa finalizado")
            break
        else:
            print("Debe seleccionar una opción válida")
            
if __name__ == "__main__":
    menu_principal()