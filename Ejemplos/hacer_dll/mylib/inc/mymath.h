#ifndef MYMATH_H
#define MYMATH_H

#ifdef _WIN32
    #ifdef BUILD_MYLIB
        #define MYLIB_API __declspec(dllexport)
    #else
        #define MYLIB_API __declspec(dllimport)
    #endif
#else
    #define MYLIB_API
#endif

MYLIB_API int suma(int a, int b);
MYLIB_API int resta(int a, int b);
MYLIB_API int multiplica(int a, int b);
MYLIB_API float divide(float a, float b);

#endif