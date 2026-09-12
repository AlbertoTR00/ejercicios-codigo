# Laboratorio de memoria en C

## Objetivo

El objetivo de este ejercicio es entender mejor cómo se organiza y utiliza la memoria de un programa en C, y cómo determinadas decisiones de implementación afectan al uso de memoria y al rendimiento.

La idea principal no es únicamente conseguir que el programa funcione, sino modificarlo deliberadamente para observar qué ocurre cuando se fuerzan distintos límites o se utilizan patrones de acceso diferentes.

Los conceptos principales que se estudiarán son:

- Stack.
- Heap.
- Memoria global y estática.
- Secciones de memoria de un ejecutable.
- Reservas dinámicas.
- Fragmentación.
- Errores de memoria.
- Localidad de memoria.
- Caché.
- Tiempo de ejecución.
- Relación entre estructura de datos y rendimiento.

---

# Ejercicio: procesamiento de una imagen

Se desea implementar un pequeño programa que simule el procesamiento de una imagen procedente de una cámara.

La imagen tendrá inicialmente las siguientes dimensiones:

```c
#define WIDTH  2048
#define HEIGHT 2048
```

Cada píxel será un valor de 16 bits:

```c
uint16_t
```

Por tanto, la imagen ocupará aproximadamente:

```text
2048 × 2048 × 2 bytes ≈ 8 MiB
```

## Parte 1 — Implementación básica

Implementar un programa en **C** que:

1. Cree una imagen de `WIDTH × HEIGHT` píxeles.
2. Inicialice cada píxel con:

```text
pixel(x, y) = (x + y) % 65536
```

3. Recorra la imagen completa y calcule:
   - valor máximo;
   - valor mínimo;
   - media;
   - suma total.
4. Mida el tiempo necesario para:
   - reservar la memoria;
   - inicializar la imagen;
   - procesarla.
5. Muestre por pantalla:
   - tamaño total de la imagen;
   - dirección inicial de la imagen;
   - resultados calculados;
   - tiempos medidos.

---

# Experimentos

Una vez funcione la versión básica, realizar los siguientes experimentos de forma independiente.

## Experimento 1 — Stack, memoria global y heap

Implementar tres versiones del almacenamiento de la imagen.

### Versión A — Stack

Declarar la imagen dentro de `main()`:

```c
int main(void)
{
    uint16_t image[HEIGHT][WIDTH];
}
```

Ejecutar el programa y observar el resultado.

Investigar:

- ¿Funciona?
- ¿Se produce un stack overflow?
- ¿Cuál es el tamaño máximo que admite antes de fallar?
- ¿Dónde se configura el tamaño del stack?

### Versión B — Memoria global

Declarar la imagen fuera de todas las funciones:

```c
uint16_t image[HEIGHT][WIDTH];

int main(void)
{
}
```

Comparar el comportamiento con la versión anterior.

### Versión C — Heap

Reservar la imagen dinámicamente:

```c
uint16_t *image =
    malloc(WIDTH * HEIGHT * sizeof(uint16_t));
```

Liberarla al finalizar:

```c
free(image);
```

Responder:

> ¿Por qué un mismo bloque de aproximadamente 8 MiB puede funcionar en unas zonas de memoria y fallar en otras?

---

# Experimento 2 — Direcciones de memoria

Crear diferentes tipos de variables:

```c
int global_var;
static int static_global_var;

int main(void)
{
    int local_var;
    static int static_local_var;
    int *heap_var = malloc(sizeof(int));
}
```

Mostrar las direcciones utilizando `%p`.

Analizar la posición relativa de:

- variables globales;
- variables estáticas;
- variables locales;
- memoria reservada mediante `malloc()`.

Crear además una función:

```c
void test(void)
{
    int local;
    printf("%p\n", (void *)&local);
}
```

Llamarla repetidamente y observar las direcciones.

---

# Experimento 3 — Crecimiento del stack

Crear una función recursiva:

```c
void recursive(unsigned int level)
{
    uint8_t buffer[1000];

    printf("%u -> %p\n", level, (void *)buffer);

    recursive(level + 1);
}
```

Realizar pruebas con diferentes tamaños de `buffer`:

```text
100 bytes
1 KiB
10 KiB
100 KiB
```

Observar:

- cómo cambian las direcciones;
- cuánto crece el stack por llamada;
- cuántas llamadas son posibles antes de fallar;
- qué error produce el sistema operativo.

Relacionar el resultado con el concepto de tamaño de stack utilizado en sistemas embebidos y linker scripts.

---

# Experimento 4 — Comportamiento del heap

Realizar varias reservas:

```c
void *a = malloc(100);
void *b = malloc(1000);
void *c = malloc(10000);
```

Mostrar las direcciones.

Posteriormente:

```c
free(b);

void *d = malloc(500);
```

Observar si el allocator reutiliza el espacio anteriormente ocupado por `b`.

Realizar diferentes combinaciones de:

```c
malloc()
free()
```

con bloques de diferentes tamaños.

Investigar:

- reutilización de bloques;
- fragmentación;
- overhead del allocator;
- diferencia entre memoria solicitada y memoria realmente consumida.

---

# Experimento 5 — Errores deliberados de memoria

Realizar cada prueba por separado.

## Double free

```c
int *ptr = malloc(sizeof(int));

free(ptr);
free(ptr);
```

## Use-after-free

```c
int *ptr = malloc(sizeof(int));

free(ptr);

*ptr = 5;
```

## Buffer overflow

```c
uint8_t *buffer = malloc(10);

buffer[10] = 1;
buffer[100] = 1;
```

## Memory leak

Reservar memoria repetidamente sin liberarla:

```c
while (1)
{
    malloc(1024);
}
```

Observar:

- si el programa falla inmediatamente o no;
- qué mensajes proporciona el sistema;
- si el error aparece en el punto donde se genera o posteriormente;
- cómo cambia el comportamiento al ejecutar con herramientas de detección de errores de memoria.

---

# Experimento 6 — Orden de acceso a memoria

Procesar la imagen de las siguientes dos formas.

## Recorrido por filas

```c
for (size_t y = 0; y < HEIGHT; y++)
{
    for (size_t x = 0; x < WIDTH; x++)
    {
        process(image[y][x]);
    }
}
```

## Recorrido por columnas

```c
for (size_t x = 0; x < WIDTH; x++)
{
    for (size_t y = 0; y < HEIGHT; y++)
    {
        process(image[y][x]);
    }
}
```

Medir el tiempo de ambas versiones.

Responder:

- ¿Existe diferencia de tiempo?
- ¿Por qué?
- ¿Cómo se almacena un array bidimensional de C en memoria?
- ¿Qué es una cache line?
- ¿Qué significa localidad espacial?
- ¿Cómo afecta el patrón de acceso al número de fallos de caché?

---

# Experimento 7 — Tamaño de los tipos

Repetir algunas pruebas utilizando:

```c
uint8_t
uint16_t
uint32_t
uint64_t
float
double
```

Comparar:

- memoria utilizada;
- tiempo de inicialización;
- tiempo de procesamiento.

Comprobar además los tamaños mediante:

```c
sizeof()
```

---

# Experimento 8 — Estructuras y alineamiento

Crear una estructura:

```c
typedef struct
{
    uint8_t  type;
    uint32_t timestamp;
    uint16_t value;
} sample_t;
```

Comprobar:

```c
sizeof(sample_t)
```

Compararlo con la suma del tamaño de sus miembros.

Cambiar el orden de los campos y observar si cambia el tamaño total.

Investigar:

- padding;
- alignment;
- estructuras packed;
- ventajas y problemas de eliminar el padding.

---

# Experimento 9 — Copias de memoria

Crear dos imágenes del mismo tamaño y comparar el tiempo necesario para copiarlas utilizando:

### Copia manual

```c
for (...)
{
    dst[i] = src[i];
}
```

### `memcpy`

```c
memcpy(dst, src, size);
```

Comparar los resultados utilizando diferentes tamaños de bloque.

---

# Experimento 10 — Tamaño del problema

Repetir las pruebas con imágenes de diferentes tamaños:

```text
256 × 256
512 × 512
1024 × 1024
2048 × 2048
4096 × 4096
8192 × 8192
```

Registrar:

- memoria utilizada;
- tiempo de inicialización;
- tiempo de procesamiento.

Intentar identificar cuándo los cambios de tamaño empiezan a producir saltos significativos de rendimiento.

---

# Análisis del ejecutable

Una vez implementado el programa, estudiar también el ejecutable generado.

Investigar las secciones:

```text
.text
.rodata
.data
.bss
heap
stack
```

Comprobar cómo cambian al mover la imagen entre:

- variable global inicializada;
- variable global sin inicializar;
- variable local;
- reserva dinámica.

Utilizar herramientas como:

```bash
size
objdump
nm
```

o sus equivalentes en Windows.

---

# Variaciones adicionales

Cuando los experimentos anteriores estén claros, ampliar el laboratorio con:

- accesos aleatorios a memoria;
- bloques grandes frente a bloques pequeños;
- arrays de estructuras frente a estructuras de arrays;
- `calloc()` frente a `malloc()`;
- `realloc()`;
- múltiples threads;
- race conditions;
- false sharing;
- memoria mapeada;
- optimizaciones `-O0`, `-O1`, `-O2`, `-O3`;
- comparar Debug frente a Release;
- comprobar el efecto de `volatile`;
- analizar el ensamblador generado por el compilador.

---

# Objetivo final

Al terminar este laboratorio se debería poder explicar con claridad:

1. Qué diferencias existen entre stack y heap.
2. Dónde viven las variables globales y estáticas.
3. Por qué el stack tiene un tamaño limitado.
4. Cómo funciona conceptualmente `malloc()`.
5. Qué es la fragmentación.
6. Por qué un acceso fuera de límites puede no fallar inmediatamente.
7. Cómo se almacena un array multidimensional en memoria.
8. Por qué el orden de acceso a memoria afecta al rendimiento.
9. Qué papel juega la caché.
10. Cómo afectan el alignment y el padding.
11. Cómo relacionar el código fuente con las secciones reales del ejecutable.
12. Por qué estas decisiones son especialmente importantes en sistemas embebidos.

La prioridad del ejercicio no es escribir la solución más elegante, sino observar qué hace realmente el ordenador y provocar situaciones límite para comprenderlas.
