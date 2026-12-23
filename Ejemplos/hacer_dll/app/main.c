#include <stdio.h>
#include "../mylib/inc/mymath.h"

int main(void)
{
    int a = 10;
    int b = 5;

    printf("Suma: %d\n", suma(a, b));
    printf("Resta: %d\n", resta(a, b));
    printf("Multiplicacion: %d\n", multiplica(a, b));
    printf("Division: %.2f\n", divide((float)a, (float)b));

    return 0;
}