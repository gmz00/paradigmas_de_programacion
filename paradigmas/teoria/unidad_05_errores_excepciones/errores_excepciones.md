## Manejo de Errores y Excepciones en Objetos

### 1. ¿Qué es un error y cuándo se manifiesta?
En el desarrollo de software, no todos los errores son iguales. Se dividen en dos grandes categorías según **cuándo** ocurren:

* **Errores Sintácticos (Tiempo de Compilación / Parseo):** Ocurren cuando escribimos mal el código (ej: nos falta cerrar un paréntesis, escribimos `int x = 2` en Python). Son los menos peligrosos porque el programa ni siquiera arranca. Te das cuenta de inmediato.
* **Errores Lógicos (Tiempo de Ejecución):** Ocurren mientras el programa está funcionando (ej: intentar dividir por cero, buscar un archivo que no existe, o intentar sacar el primer elemento de una lista vacía). Si no se manejan, provocan que el programa colapse (crash) o, peor aún, que genere un "Fallo Silencioso".

### 2. El peligro del "Fallo Silencioso" (Por qué no devolver valores mágicos)
Imaginemos una función que busca el primer número par en una lista. Si la lista no tiene pares, una mala práctica común es devolver `0`, `-1`, `False` o una lista vacía. 

**¿Por qué está mal?**
Porque el programa que llamó a la función no sabe que ocurrió un error. Toma ese `0` (que es "basura" o un dato corrupto) y lo sigue usando para hacer cálculos más adelante. Esto genera un **bug rastrero**: el programa explota 50 líneas más abajo y es imposible saber de dónde salió el error original.

### 3. La solución: Las Excepciones (Los errores son Objetos)

En el paradigma orientado a objetos, cuando algo sale mal, no devolvemos un valor falso. En su lugar, **lanzamos una Excepción**. 
Una excepción es, literalmente, un objeto instanciado a partir de la clase madre `Exception` (o de sus hijas).

**Buenas prácticas: Excepciones Personalizadas**
Nunca conviene lanzar una `Exception` genérica, porque el sistema no sabrá qué fue exactamente lo que falló. Lo correcto es aplicar **Herencia** para crear nuestros propios errores semánticos:

```python
# Creamos nuestro error específico heredando de Exception
class ListaSinParesError(Exception):
    pass

```

### 4. Lanzar un error (raise)
La palabra reservada raise sirve para detonar la excepción. Funciona como una bengala de emergencia: interrumpe el flujo normal y secuencial del programa de forma inmediata. La función no devuelve nada (no hay return), simplemente aborta.

```python

def devolver_primer_par(lista): 
    lista_filtrada = list(filter(lambda x: x % 2 == 0, lista))
    
    if len(lista_filtrada) == 0:
        # Instanciamos el objeto de nuestro error y lo lanzamos
        raise ListaSinParesError("La lista ingresada no contiene números pares.")
        
    return lista_filtrada[0]

```


### 5. Manejar el error (try / except)
Lanzar el error está perfecto, pero alguien tiene que atajarlo para que el programa no se cierre de forma abrupta. Para eso usamos el bloque try / except.
Regla de oro: El try se coloca en las capas más altas del programa (ej: la interfaz del usuario, el menú principal), nunca dentro de la función matemática o de negocio.


```python

def main():
    numeros = [1, 3, 5]
    
    try:
        # Intentamos ejecutar el código que sabemos que puede explotar
        resultado = devolver_primer_par(numeros)
        print(f"El par es: {resultado}")
        
    except ListaSinParesError as e:
        # Si explota NUESTRO error, caemos acá. El programa no se cierra.
        # La variable 'e' guarda el objeto del error instanciado.
        print(f"Aviso: {e}")

```
### 6. Testing Unitario de Excepciones (Pytest)
Cuando testeamos el "camino triste" (el escenario donde sabemos que el código tiene que fallar), no usamos un assert == tradicional.
Usamos el gestor de contexto with pytest.raises(...) para decirle al framework de pruebas: "Ojo, acá tiene que ocurrir una explosión de este tipo específico". 


```python 

import pytest

def test_devolver_primer_par_falla_con_lista_impar():
    lista_impares = [1, 3, 5]
    
    # El test DA VERDE si la función lanza exactamente ListaSinParesError.
    # El test DA ROJO si la función devuelve un valor o lanza un error distinto.
    with pytest.raises(ListaSinParesError):
        devolver_primer_par(lista_impares)

```