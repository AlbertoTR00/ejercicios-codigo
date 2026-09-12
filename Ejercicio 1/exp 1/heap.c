#include <stdio.h>
#include <time.h>
#include <stdint.h>
#include <stdlib.h>

#define WIDTH  2048
#define HEIGHT 2048

int main() {

    // Reservamos memoria dináminca que entra en el heap.
    clock_t t0_reserva = clock();
    uint16_t *img = (size_t)malloc(WIDTH * HEIGHT * sizeof(uint16_t));
    clock_t t1_reserva = clock();

    if(img == NULL) {
        printf("Error al reservar memoria\n");
        return 1;
    }

    // Inicializamos valores
    clock_t t0_inicializar = clock();
    for(int i=0; i < HEIGHT; i++){
        for(int j=0; j < WIDTH; j++){
            img[i*WIDTH + j] = (i + j)%65536;
        }
    }
    clock_t t1_inicializar = clock();

    // Recorremos y calculamos
    uint16_t val_max=0, val_min=UINT16_MAX, val_med=0;
    uint64_t val_sum=0;
    clock_t t0_procesar = clock();
    for(int i=0; i < HEIGHT; i++){
        for(int j=0; j < WIDTH; j++){
            val_sum = val_sum + img[i*WIDTH + j];
            if(img[i*WIDTH + j] > val_max){
                val_max = img[i*WIDTH + j];
            }
            if(img[i*WIDTH + j] < val_min){
                val_min = img[i*WIDTH + j];
            }
        }
    }
    val_med = val_sum / (WIDTH * HEIGHT);
    clock_t t1_procesar = clock();

    clock_t t0_free = clock();
    free(img);
    clock_t t1_free = clock();

    // Mostrar resultados
    printf("Tamano total de la imagen: %d x %d\n", WIDTH, HEIGHT);
    printf("Direccion inicial de la imagen: 0x%p\n", img);
    printf("Valor maximo: %d\n", val_max);
    printf("Valor minimo: %d\n", val_min);
    printf("Suma de valores: %llu\n", val_sum);
    printf("Valor medio: %d\n", val_med);

    clock_t t0_free = clock();
    free(img);
    clock_t t1_free = clock();

    printf("Tiempo de reserva: %f\n", (double)(t1_reserva - t0_reserva) / CLOCKS_PER_SEC);
    printf("Tiempo de inicializacion: %f\n", (double)(t1_inicializar - t0_inicializar) / CLOCKS_PER_SEC);
    printf("Tiempo de procesamiento: %f\n", (double)(t1_procesar - t0_procesar) / CLOCKS_PER_SEC);
    printf("Tiempo de liberacion: %f\n", (double)(t1_free - t0_free) / CLOCKS_PER_SEC);

    return 0;
}

