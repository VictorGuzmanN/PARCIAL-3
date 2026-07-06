import funciones
from peliculas import crud
    
def menuPrincipal():
    print("\t\t....:::: M E N U  P R I N C I P A L ::::...\n")
    opcion=input("\n\t1.- Agregar\n\t2.- Borrar\n\t3.- Modificar\n\t4.- Mostrar\n\t5.- Buscar\n\t6.- Limpiar\n\t7.- Salir\n\t\tEscribe una opción: ").strip()
    return opcion
     
def agregarPeliculas(conexionBD):
    print("\t\t....:::: AGREGAR PELICULAS ::::...\n")
    peli=input("Ingresa la pelicula: ").upper().strip()
    #Insertar en la BD
    respuesta=crud.insertar(peli,conexionBD)
    if respuesta:
        funciones.accionExitosa()
    else:
        funciones.accionNOExitosa()
    
def mostrarPeliculas(conexionBD):
    print("\t\t....:::: MOSTRAR PELICULAS ::::...\n")
    print("\tCódigo\t\tPelícula")
    #Consultar en la BD
    peli=crud.consultar(conexionBD)
    for i in peli:
        print(f"\t{i[0]}\t\t{i[1]}")
    funciones.espereTecla()
   
def limpiarPeliculas(conexionBD):
     print("\t\t....:::: BORRRAS TODAS PELICULAS ::::...\n") 
     opc=""
     while opc!="si" and opc!="no":
        opc=input("¿Deseas borrar TODAS las peliculas (Si/No)? ").lower().strip()
        if opc=="si":
            respuesta=crud.vaciar(conexionBD)
            if respuesta:
              funciones.accionExitosa()
            else:
              funciones.accionNOExitosa() 
            funciones.espereTecla()    
     
def buscarPeliculas(conexionBD):
    print("\t\t........:::: BUSCAR PELÍCULAS ::::........\n")
    peli_usuario = input("Escribe el nombre de la película: ").upper().strip()
    
    cursor = conexionBD.cursor()
    
    # Consulta usando el nombre real de tu columna: datos_pelicula
    query = "SELECT id, datos_pelicula FROM peliculas WHERE datos_pelicula = %s" 
    
    try:
        cursor.execute(query, (peli_usuario,))
        resultados = cursor.fetchall()
        
        if resultados:
            print("\tCódigo\t\tPelícula")
            for fila in resultados:
                print(f"\t{fila[0]}\t\t{fila[1]}")
            funciones.espereTecla()
        else:
            input("\n\t...¡No existe la película que andas buscando!...")
    except Exception as e:
        print(f"Error en la consulta exacta: {e}")
        funciones.espereTecla()

def borrarPeliculas(conexionBD):
    posiciones=[]
    print("\t\t....:::: BORRAR PELICULAS ::::...\n")   
    peli=input("Escribe el nombre de la pelicula: ").upper().strip()
    if peli in peli:
        for i in range(0,len(peli)):
            if peli==peli[i]:
              opc=input("¿Deseas borrar la pelicula (Si/No)? ").lower().strip()
              while opc!="si" and opc!="no":
                opc=input("¿Deseas borrar la pelicula (Si/No)? ").lower().strip()
              if opc=="si":
                posiciones.append(i)
        if len(posiciones)>0:
            for i in range(0,len(posiciones)):
                peli.remove(peli)
        funciones.accionExitosa()
    else:
        input("\n\t...¡No existe la pelicula que andas buscando!...")

def modificarPeliculas(conexionBD):
    print("\t\t........:::: MODIFICAR PELÍCULAS ::::........\n")
    peli_usuario = input("Escribe el nombre de la película a modificar: ").upper().strip()
    
    cursor = conexionBD.cursor()
    
    # 1. Buscamos si la película existe en la base de datos
    query_buscar = "SELECT id FROM peliculas WHERE datos_pelicula = %s"
    cursor.execute(query_buscar, (peli_usuario,))
    resultado = cursor.fetchone()
    
    if resultado:
        # Preguntamos si realmente desea modificarla
        opc = ""
        while opc != "si" and opc != "no":
            opc = input("¿Deseas modificar la película (Si/No)? ").lower().strip()
            
        if opc == "si":
            nuevo_nombre = input("Escribe el nuevo nombre: ").upper().strip()
            
            # 2. Actualizamos el registro usando la columna 'datos_pelicula'
            query_actualizar = "UPDATE peliculas SET datos_pelicula = %s WHERE datos_pelicula = %s"
            cursor.execute(query_actualizar, (nuevo_nombre, peli_usuario))
            conexionBD.commit()  # Guardamos los cambios de manera segura
            
            funciones.accionExitosa()
    else:
        input("\n\t...¡No existe la película que andas buscando!...")

