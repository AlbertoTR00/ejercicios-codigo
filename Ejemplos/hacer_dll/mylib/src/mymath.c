#include "../inc/mymath.h"

int suma(int a, int b)
{
    return a + b;
}

int resta(int a, int b)
{
    return a - b;
}

int multiplica(int a, int b)
{
    return a * b;
}

float divide(float a, float b)
{
    if (b == 0.0f) {
        return 0.0f;
    }

    return a / b;
}