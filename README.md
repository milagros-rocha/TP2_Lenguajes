Resolución completa de la Práctica 2. El trabajo consiste en leer un archivo CSV con datos de entrenamientos de campeones de un juego. Se procesa la información utilizando la librería estándar de Python (csv, datetime y collections), y genera estadísticas relacionadas con la cantidad de entrenamientos y los días de la semana.  
El programa principal está en el archivo `tp2_lenguajes.py`. Al ejecutarlo,  se muestra en consola resultados de el día o los días con mayor cantidad de entrenamientos, el número de días transcurridos entre la primera y la última sesión, el campeón que más entrenó, el promedio de entrenamientos por día y el campeón con mayor actividad los fines de semana.  

Además, el programa crea automáticamente una carpeta llamada `salida`, en la cual se generan dos archivos:  
- un archivo CSV con la cantidad total de entrenamientos por campeón.
- un archivo JSON que resume el total de registros y el detalle por cada día de la semana.  

Para ejecutar el trabajo se necesita correr el archivo `tp2_lenguajes.py`. Los resultados se muetsran por pantalla y se guardan en la carpeta `salida`.  
La estructura final del repositorio incluye el script, el archivo de datos original (`actividad_2.csv`) y los archivos de salida generados.
