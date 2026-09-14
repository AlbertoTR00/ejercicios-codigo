# Compilar DLL

Con este comando conseguimos compilar la DLL:
```powershell
gcc -DBUILD_MYLIB -Iinclude -shared src/mymath.c "-Wl,--out-implib,libmymath.a" -o mymath.dll
```

Con -DBUILD_MYLIB estamos activando la exportacion de las funciones.
Con -shared, decimos que queremos compilar una libreria compartida.
Argumentos: ???

Con esto generamos el .dll y el .a que podemos usar para implementar otros programas.

Para crear un programa haciendo uso de esta libreria se importa el .h como cualquier otra libreria.
Para compilar usamos:
```powershell
gcc app/main.c -Imylib/inc -Lmylib -lmymhat -o app/programa.exe
```
-Imylib/inc: Aqui busca la libreria .h.
-Lmylib: Aqui le dices que mire en la carpeta mylib.
-lmymhat: Aqui dices que libreria buscar.
