#include <stdio.h>
#include <time.h>
#include <stdint.h>

// Tamaño que entra en el stack por defecto, si se quiere mas hay que aumentar el tamaño del stack al compilar.
#define WIDTH  512
#define HEIGHT 512

int main() {

    // Creamos la imagen: Al declararla en el main se define en el stack.
    clock_t t0_reserva = clock(); // Este realmente no es el tiempo de reserva, ya que la reserva se hace al entrar en el main.
    uint16_t img[WIDTH][HEIGHT] = {0};
    clock_t t1_reserva = clock();

    // Inicializamos valores
    clock_t t0_inicializar = clock();
    for(int i=0; i < HEIGHT; i++){
        for(int j=0; j < WIDTH; j++){
            img[i][j] = (i + j)%65536;
        }
    }
    clock_t t1_inicializar = clock();

    // Recorremos y calculamos
    uint16_t val_max=0, val_min=UINT16_MAX, val_med=0;
    uint64_t val_sum=0;
    clock_t t0_procesar = clock();
    for(int i=0; i < HEIGHT; i++){
        for(int j=0; j < WIDTH; j++){
            val_sum = val_sum + img[i][j];
            if(img[i][j] > val_max){
                val_max = img[i][j];
            }
            if(img[i][j] < val_min){
                val_min = img[i][j];
            }
        }
    }
    val_med = val_sum / (WIDTH * HEIGHT);

    clock_t t1_procesar = clock();

    // Mostrar resultados
    printf("Tamano total de la imagen: %d x %d\n", WIDTH, HEIGHT);
    printf("Direccion inicial de la imagen: 0x%p\n", img);
    printf("Valor maximo: %d\n", val_max);
    printf("Valor minimo: %d\n", val_min);
    printf("Suma de valores: %llu\n", val_sum);
    printf("Valor medio: %d\n", val_med);

    printf("Tiempo de reserva: %f\n", (double)(t1_reserva - t0_reserva) / CLOCKS_PER_SEC);
    printf("Tiempo de inicializacion: %f\n", (double)(t1_inicializar - t0_inicializar) / CLOCKS_PER_SEC);
    printf("Tiempo de procesamiento: %f\n", (double)(t1_procesar - t0_procesar) / CLOCKS_PER_SEC);

    return 0;
}

