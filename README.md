# Analizador de rendimiento en Valorant

## Lógica y funcionamiento
Valorant es un shooter multijugador competitivo en el que la mejora individual se complica por la falta de métricas y análisis claros y objetivos del rendimiento en las partidas. Para resolver esto, se creó un programa de Python enfocado en el almacenamiento y procesamiento de los datos. Este programa crea y gestiona un CSV. 

Al momento de iniciar el programa, se presenta un menú interactivo con opciones de registrar una partida, ver estadísticas generales, analizar rendimiento o ver la lista de agentes o mapas disponibles para ayudar con el registro. 

Al momento de registrar una partida, el programa le solicita al usuario la fecha, el mapa, el agente, las bajas, las muertes, las asistencias, las rondas y el resultado (win/loss). El programa valida que estos datos sean posibles en una partida de Valorant; para los agentes y mapas requiere que estén dentro de la lista definida al inicio del código, para muertes, bajas y asistencias, verifica que sean números mayores o iguales a 0, para las rondas verifica que sean mayores o iguales a 1  y para la fecha verifica que esté en el formato mandatorio (DD/MM/AAAA). Cuando un dato no es válido, lo vuelve a solicitar hasta que el usuario ingrese un valor válido.

Al calcular estadísticas, se calculan e imprimen los siguientes datos: Partidas jugadas, partidas ganadas, partidas perdidas, win rate, bajas promedio, muertes promedio, K/D global. 

Al analizar el rendimiento, el código obtiene los mapas y agentes con mayor win rate y K/D, además de indicar cuando hay un empate mediante el uso de plural.

Si el usuario elige la opción de ver lista de agentes o mapas, el código muestra los agentes o los mapas que el usuario puede ingresar al momento de registrar una partida.

El procesamiento y almacenamiento de los datos se manejan mediante Pandas y un archivo CSV, para garantizar la persistencia de los registros entre ejecuciones.

Finalmente, el código está modularizado, y las funciones para calcular las estadísticas generales y hacer el análisis de rendimiento están definidas en un archivo aparte llamado “analisis_valorant”. En el código principal se importa este módulo propio y se llaman en main().

## Archivos del repositorio
- **Proyecto.py:** El archivo principal del programa, en donde se encuentra main, la función de registro y sus verificaciones.
- **analisis_valorant.py:** El módulo propio con las funciones para analizar el rendimiento y calcular las estadísticas generales.
- **datos_proyecto.csv:** El archivo en el que se guardan los datos de las partidas registradas, es opcional, ya que si este no existe el código lo crea. Sin embargo, se incluye una muestra en la entrega para poder realizar las pruebas de las funciones de analizar rendimiento y generar las estadísticas generales.

## Requisitos e instalación
- **Python** en una versión posterior a la 3.10
- **Pandas:** Se instala en la terminal del editor de código con el comando pip install pandas 

## Pasos de ejecución
- Descargar los archivos del proyecto 
- Abrir el archivo Proyecto.py en un IDE como VS Code o Pycharm y asegurarse de que Proyecto.py y analisis_valorant.py se encuentren en la misma carpeta, ya que en el código se usan referencias relativas
- Correr el código y seleccionar la opción deseada


## Autoría
- Rafael Retana López
- A01716023
- Este proyecto fue desarrollado para la materia TC1038 del ITESM

## Liga del repositorio
https://github.com/rafartn/Proyecto_TC1038

