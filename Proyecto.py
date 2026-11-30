'''Repositorio de GitHub: https://github.com/rafartn/Proyecto_TC1038
En este código se reemplazaron 2 elementos vistos en clase por elementos homónimos en la librería de Pandas
 - Lectura y escritura de archivos con open() con 'r' y con 'w' o 'a': Se implementa la lectura de archivos en el bloque
 try de la función verificar_csv() (pd.read_csv()), la creación de archivos en el bloque except de la función verificar_csv()
  (datos.to_csv(), que usa el modo 'w' implícitamente) y la agregación de información a un archivo con el modo 'a' al
  momento de agregar una nueva partida en la función de registro() (df1.to_csv(... mode='a' ...))
 - Utilización de matrices: Se implementan DataFrames de Pandas, que así como las matrices, son arreglos bidimensionales
 de filas y columnas. Pandas evita riesgos de indexación manual y permite realizar operaciones en toda una línea de manera más
 limpia y eficiente, ya que al estar Pandas basado en Numpy, su procesamiento es más eficiente.
 En este código se implementa el uso de procesamiento de cadenas en la función verificar_fecha(), se usan las funciones
 replace(), join() y split()'''

import pandas as pd
from datetime import datetime
import analisis_valorant as av

AHORA=datetime.now()
MAPAS=("Abyss", "Ascent", "Bind", "Breeze", "Corrode", "Haven", "Icebox", "Lotus", "Pearl", "Split", "Sunset", "Fracture")
AGENTES=("Brimstone", "Viper", "Omen", "Sova", "Sage", "Phoenix", "Raze", "Cypher", "Jett", "Reyna", "Killjoy", "Breach", "Fade", "Chamber", "Neon", "Kay/o", "Yoru", "Astra", "Harbor", "Gekko", "Deadlock", "Iso", "Clove", "Vyse", "Waylay", "Tejo", "Miks", "Hush")
columnas=['fecha','mapa', 'agente', 'bajas', 'muertes', 'asistencias', 'rondas', 'resultado']

def verificar_fecha(fecha, lista):
    '''Esta función verifica que la fecha sea de un formato adecuado
    Le adjunta la fecha a la lista si es de formato adecuado e indica si no lo es
    Regresa si la fecha es válida y la lista a adjuntar al csv
    Esta es una nueva funcionalidad con respecto al avance 2,
    incluye el uso de funciones de manejo de cadenas vistas en clase como join(), split() o replace()'''
    flag=True
    #Primero se quitan los espacios de la fecha
    fecha=fecha.replace(" ", "")
    #Luego se verifica que hayan números o divisores en la fecha
    for c in fecha:
        if c not in ("1234567890/"):
            flag=False
    #Se divide después según el divisor
    fecha=fecha.split("/")
    #Se verifican varios lineamientos
    try:
        if len(fecha) != 3:
            flag=False
        # Permitiremos registrar años de partidas pasadas, pero no antes de la sálida del juego Valorant, que fue en 2020
        elif int(fecha[0]) not in range(1, 32) or int(fecha[1]) not in range (1, 13) or int(fecha[2]) not in range(2020, AHORA.year+1):
            flag=False
    except:
        flag=False
    if flag:
        fecha="/".join(fecha)
        lista.append(fecha)
    else:
        print("La fecha ingresada no es válida")
    return flag, lista

'''Función que verifica que exista el archivo csv y lo crea en caso de que no
El programa se desarrolla en un csv para que sea posible guardar los datos incluso cuando el código se termina'''
def verificar_csv():
    try:
        datos=pd.read_csv(r"datos_proyecto.csv")
    except:
        datos=pd.DataFrame(columns=columnas)
        datos.to_csv(r"datos_proyecto.csv", index=False )
        print("no existe el archivo")
    return datos

'''Función que verifica que el número de rondas sea válido y lo agrega a la lista en caso de serlo.
En previos avances, se requería que fueran al menos 13 rondas, pero se cambió para esta entrega final, ya que una 
partida puede terminar antes de las 13 rondas si un equipo se rinde'''
def verificar_rondas(num, lista):
    if num>=1:
        lista.append(num)
        return True, lista
    else:
        print("Ingrese un valor valido")
        return False, lista

#Función que verifica que un número sea positivo y lo agrega a la lista en caso de serlo
def verificar_numeros(num, lista):
    if num>=0:
        lista.append(num)
        return True, lista
    else:
        print("Ingrese un valor valido")
        return False, lista

#Función que registra los datos de una nueva partida,
#se asegura de que sean válidos (volviéndolos a pedir en caso de no serlo hasta que sí lo sean),
#los agrega a una lista auxiliar
#y agrega la lista auxiliar al archivo csv de datos con el que se está trabajando
def registro():
    lista1=[]
    fecha_verify=False
    while not fecha_verify:
        fecha=input("Ingrese la fecha del registro, el formato requerido es DD/MM/AAAA (incluya las barras diagonales) : ")
        fecha_verify, lista1=verificar_fecha(fecha, lista1)


    while True:
        mapa=input("Ingrese el mapa de la partida: ").capitalize()
        if mapa in MAPAS:
            lista1.append(mapa)
            break
        else:
            print("Ingrese un valor valido")

    while True:
        agente=input("Ingrese el agente de la partida sin usar mayúsculas: ").capitalize()
        if agente in AGENTES:
            lista1.append(agente)
            break
        else:
            print("Ingrese un valor valido")

    bajas_verify=False
    while not bajas_verify:
        bajas=int(input("Ingrese el número de bajas que obtuvo durante la partida: "))
        bajas_verify, lista1 = verificar_numeros(bajas, lista1)

    muertes_verify=False
    while not muertes_verify:
        muertes=int(input("Introduzca la cantidad de veces que fue eliminado durante la partida: "))
        muertes_verify, lista1=verificar_numeros(muertes, lista1)

    asistencias_verify = False
    while not asistencias_verify:
        asistencias = int(input("Introduzca la cantidad de asistencias que obtuvo durante la partida: "))
        asistencias_verify, lista1 = verificar_numeros(asistencias, lista1)

    rondas_verify = False
    while not rondas_verify:
        rondas = int(input("Ingrese la cantidad de rondas que hubo en la partida: "))
        rondas_verify, lista1 = verificar_rondas(rondas, lista1)

    #Aquí se pide al usuario si ganó la partida y convierte el valor a un booleano
    #para facilitar el análisis de las partidas
    resultado=int(input("¿Ganó la partida? (Ingrese 1 para sí y 2 para no): "))
    if resultado==1:
        resultado=True
    else:
        resultado=False
    lista1.append(resultado)

    #En este apartado se agrega la lista auxiliar de la partida al archivo csv con el que se está trabajando
    #y previene que el código se termine por un error si hay un problema,
    #indicando al usuario que no fue posible guardar la partida
    try:
        df1=pd.DataFrame([lista1], columns=columnas)
        df1.to_csv(r"datos_proyecto.csv", index=False, mode="a", header=False)
        print("La partida fue guardada con éxito")
    except:
        print("La partida no pudo ser guardada, intente de nuevo")


def main():
    verificar_csv()
    #choice inicia con un valor arbitrario, para que sea diferente a 6 y el menú se muestre
    #Después, se mantiene un ciclo en donde se muestra el menú hasta que se selecciona la opción de terminar el código
    choice="inicio"
    print("Este programa tiene como objetivo ayudarte a analizar el rendimiento en tus partidas de Valorant")
    while choice != "salir" and choice != 6:
        print("\nTienes 6 opciones")
        print("1. Registrar partida")
        print("2. Ver estadísticas")
        print("3. Analizar rendimiento")
        #Con el propósito de añadir la función enumerate al código, se incluyeron funciones para mostrar todos los agentes o mapas disponibles
        #Éstas son nuevas funcionalidades con respecto al avance 2, muestran con un for que recorre listas todos los agentes y mapas válidos a incluir
        print("4. Revisar lista de agentes")
        print("5. Revisar lista de mapas")
        print("6. Salir")
        choice=int(input("\nElige la opción que requieras seleccionando el número que le corresponda: "))

        match choice:
            case 1:
                registro()
                datos = verificar_csv()

                '''Tanto en la opción 2 como en la opción 3,
                antes de ejecutar la instrucción, se evalúa que haya partidas que analizar
                y se indica en el caso de que no haya '''
            case 2:
                datos=verificar_csv()
                if datos['agente'].count()==0:
                    print("No hay partidas que analizar")
                else:
                    av.calculo_estadisticas(datos) #Se llama la función para calcular
            case 3:
                datos=verificar_csv()
                if datos['agente'].count()==0:
                    print("No hay partidas que analizar")
                else:
                    av.analisis_rendimiento(datos, MAPAS, AGENTES)
            case 4:
                print("AGENTES")
                print("-----------------------------------")
                for i, agente in enumerate(AGENTES):
                    print(f"{i}: {agente}")
            case 5:
                print("MAPAS")
                print("-----------------------------------")
                for i, mapa in enumerate(MAPAS):
                    print(f"{i}: {mapa}")

main()