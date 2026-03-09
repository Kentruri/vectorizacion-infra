# Ejercicio 2: Simulación de Vectorización (C/Python - Taxonomía SIMD)
Basado en la Lección 03 y el concepto de aplicar la misma instrucción a múltiples datos.
### Reto: 
Implementar la suma de dos vectores de 10 millones de elementos. Primero usando un bucle for tradicional y luego usando numpy (en Python) o directivas de vectorización (en C).
### Objetivo:
Identificar cómo el modelo SIMD (Single Instruction, Multiple Data) acelera drásticamente tareas de procesamiento de señales o datos científicos.

## Información de actividad
El ejercicio es bastante similar al que se desarrolló en clase desde la parte de la lógica del aplicativo. Es decir, es también sumar los elementos de un vector muy grande pero esta vez se usará la librería 'numpy'. 
En este orden de ideas también deberá ejecutar su programa con varios hilos: 1, 2, 4 y 8 hilos. Para cada versión del programa deberá ejecutarla 5 veces y medir el tiempo de ejecución en cada vez. Se saca el promedio como se indicó anteriormente. Calcule la eficiencia.
Calcule el factor de la versión con procesos vs la versión con numpy. ¿Cuál fue la mejor versión? ¿De qué tanto fue la mejora?

## Como ejecutar

### 1. Crear entorno virtual e instalar dependencias
```bash
python3 -m venv venv
source venv/bin/activate
pip install numpy
```

### 2. Ejecutar el benchmark completo
Ejecuta todas las versiones (1, 2, 4, 8 procesos + numpy) con 5 ejecuciones cada una, descarta el mejor y peor tiempo, y muestra la tabla con speedup y eficiencia:
```bash
python benchmark.py
```

### 3. Ejecutar versiones individualmente
```bash
# Version con procesos (bucle for + multiprocessing)
python vector_sum_processes.py 1
python vector_sum_processes.py 2
python vector_sum_processes.py 4
python vector_sum_processes.py 8

# Version con numpy (SIMD)
python vector_sum_numpy.py
```

### Entregable:
- Deberán entregar un repositorio en GitHub/GitLab con el código de la versión con procesos y con numpy. 
- Deberá tener en la descripción del repositorio la manera como se ejecuta cada versión de su programa, los tiempos de ejecución, los valores del speedup y la eficiencia. 
- Deberá indicar las observaciones/conclusiones basadas en los valores observados.
- Esta tarea se pueda hacer en grupo de personas no superior a 3 personas y deberán entregar un video con duración no superior a 5 minutos donde se pueda evidenciar una única ejecución de cada versión del programa (con 1, 2, 4 y 8 hilos). En ese vídeo también deberán analizar los resultados obtenidos. En el vídeo deben participar todos los integrantes del grupo.
