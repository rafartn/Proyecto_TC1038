def calculo_estadisticas(df):
    total_partidas=df['fecha'].count()
    total_victorias=df['resultado'].sum()
    total_derrotas=total_partidas-total_victorias
    bajas_promedio=df['bajas'].mean()
    muertes_promedio=df['muertes'].mean()
    win_rate = total_victorias / total_partidas

    #Aquí se verifica que haya más de 0 muertes totales antes de dividir sobre ellas en kd global
    #con el objetivo de evitar un error por dividir sobre 0
    if muertes_promedio==0:
        kd_global = bajas_promedio
    else:
        kd_global=bajas_promedio/muertes_promedio

    print(f"\nPartidas jugadas: {total_partidas}")
    print(f"Partidas ganadas: {total_victorias}")
    print(f"Partidas perdidas: {total_derrotas}")
    print(f"Win rate: {win_rate}")
    print(f"Bajas promedio: {bajas_promedio}")
    print(f"Muertes promedio: {muertes_promedio}")
    print(f"K/D global: {kd_global}")

'''Se unieron las 4 funciones de análisis en una sola
Se pide el elemento (mapa o agente) y el dato buscado (K/D o win rate) para lograrlo'''
def analizar_maximo(df, lista, elemento, dato_buscado):
    maximo_num=0
    maximo=[]
    for i in lista:
        #Primero se obtienen las partidas totales jugadas con ese agente o mapa
        partidas_totales = df[df[elemento] == i]['agente'].count()
        #Si se busca el K/D rate, se hacen los cálculos para encontrarlo
        if dato_buscado=="kd":
            bajas_totales=df[df[elemento] == i]['bajas'].sum()
            muertes_totales = df[df[elemento] == i]['muertes'].sum()

            '''Aquí se protege de errores, si  no hubieron muertes en la partida el K/D rate se define como la cantidad de bajas
            Además, si no se han jugado partidas con ese mapa, el K/D rate es igual a 0'''
            if partidas_totales == 0:
                num = 0
            elif muertes_totales == 0:
                num = bajas_totales
            else:
                num = bajas_totales / muertes_totales

        #Si se busca el win rate, se hacen los cálculos para encontrarlo
        elif dato_buscado=="wr":
            '''Para saber si ganó no se tiene que aplicar un filtro extra, ya que el valor de resultado está guardado como booleano,
            lo que significa que si se ganó se suma 1 y si se perdió se suma 0 (nada)'''
            victorias_totales = df[df[elemento] == i]['resultado'].sum()
            # Aquí se protege de errores, si no se han jugado partidas con ese mapa, el win rate será de 0
            if partidas_totales == 0:
                num = 0
            else:
                num = victorias_totales / partidas_totales
        if num > maximo_num:
            maximo_num = num
            maximo = [i]
            empate = False
        elif num == maximo_num:
            empate = True
            maximo.append(i)
    return maximo, empate




#Función que calcula e imprime los mapas y agentes con mayor win y K/D rate,
#usando funciones para cada valor
#y diferenciando el print dependiendo si hubo un empate entre 2 o más agentes o mapas
def analisis_rendimiento(df, MAPAS, AGENTES):
    kd_mapa_max, empate_mapa_kd=analizar_maximo(df, MAPAS, 'mapa','kd')
    if empate_mapa_kd:
        print(f"\nMapas con mayor K/D: {', '.join(kd_mapa_max)}")
    else:
        print(f"\nMapa con mayor K/D: {', '.join(kd_mapa_max)}")

    kd_agente_max, empate_agente_kd=analizar_maximo(df, AGENTES, 'agente', 'kd')
    if empate_agente_kd:
        print(f"Agentes con mayor K/D: {', '.join(kd_agente_max)}")
    else:
        print(f"Agente con mayor K/D: {', '.join(kd_agente_max)}")

    wr_mapa_max, empate_mapa_wr=analizar_maximo(df, MAPAS, 'mapa', 'wr')
    if empate_mapa_wr:
        print(f"Mapas con mayor Win Rate: {', '.join(wr_mapa_max)}")
    else:
        print(f"Mapa con mayor Win Rate: {', '.join(wr_mapa_max)}")

    wr_agente_max, empate_agente_wr = analizar_maximo(df, AGENTES, 'agente', 'wr')
    if empate_agente_wr:
        print(f"Agentes con mayor Win Rate: {', '.join(wr_agente_max)}")
    else:
        print(f"Agente con mayor Win Rate: {', '.join(wr_agente_max)}")
