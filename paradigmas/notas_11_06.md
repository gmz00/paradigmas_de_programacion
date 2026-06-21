## 11/06
# Parcial 25/06

# Temas
    - objetos
    - clases
    - herencia
    - orden superior y expresiones lambda
    - colecciones (listas, conjuntos y diccionarios)
    - excepciones (manejo de errores)
    - testin unitario (con pytest)

# Modalidad Teorico-Practica

- Consigna practica, la cual incluye los temas donde los primeros 3 esten resueltos de manera incorrecta.
Hay que arreglarla y justificar (con teoria)
- Preguntas teoricas 


# Manejo de errores (en objetos)

Que es un error? 
Existen diferentes tipos de errores, por ejemplo:
Tenemos errores sintacticos, los cuales conllevan a que ni siquiera compile.
Errores logicos, formula equivocada / falla en el entendimiento
A priori se puede decir que los errores sintacticos no son tan graves como los errores logicos, ya que los sintacticos
te das cuenta antes de que se ejecute el programa, ya que no da a lugar a que ocurra. 

Cuando se manifiestan los errores? 
Pueden ocurrir en tiempo de compilacion o tiempo de ejecucion. 
Los de compilacion se lo puede atacar con chequeos estaticos, en python no sucede, pero en otros lenguajes, cuando ponemos por ejemplo
```python
int x = 2;
string s = "abc"
return x + 5
```
Los errores de ejecucion, llevan en un bug, estos se pueden atacar por medio de testing.

En resumen, los errores logicos, son mucho mas peligrosos que los bugs sintacticos.

Hay que utilizar "testing". 

Ejemplo, si tenemos lo siguiente: 
```python
# como podemos hacerlo
# caso feliz
def devolver_primer_par(lista): 
#podemos utilizar filter, y la funcion va a ser lambda, la cual 
    listaf = filter(lambda x: x % 2 == 0,lista)
    return listaf[0]
```
que error puede haber? filter te devuelve si el resultado es false, la lista vacia. 
Que pasaria si le pedimos lista, [0] y la lista es vacia? hay un error. 
Podemos hacer lo siguiente 

```python
# caso triste
# no podemos hacer que printee un mensaje, ni tampoco podemos hacer que nos devuelva una lista vacia, ya que el que llama la lista tiene que saber que devuelve, nos esta devolviendo una lista y nosotros pedimos que nos devuelva un numero par el cual no es una lista.
# Si nos llega a devolver un cero, vamos a arrastrar ese cero el cual es un numero, tenemos un bug. 


def devolver_primer_par(lista): 
#podemos utilizar filter, y la funcion va a ser lambda, la cual 
    listaf = filter(lambda x: x % 2 == 0,lista)

        return listaf[0]

```

# Los errores son objetos, excepciones (clase Exception).

Exeption => mensaje. 

```python

# Esto es un objeto de tipo Exception, estariamos instanciando la clase Exception. 
raise Exception("lista vacia")


```

La exception no es un valor de retorno. 
Raise rompe la secuencialidad de la ejecucion del codigo. 

Manejar la excepción. 
Try/catch -> tri/except

```python
def f2 ():
    ...
    ...
    f1()
except Exception:
        # Manejo el error (depende del tipo de error, si fuera un error terminal no se puede hacer nada. Si es un error critico, se terminara el programa. Pero si fuera un error recuperable)
        #Ej: si no llega a haber una carpeta en la cual dejar un archivo, se la crea
        # crear_carpeta()
        
```

En simples palabras, lo que hace el Except, es cortar la funcion, que no te devuelva un valor o algo por el estilo, ya que eso hace que termine la funcion y no devuelva nada, asi luego no arrastramos ese valor erroneo 

# try
Si yo pongo el try en el nivel mas alto de mi programa, a la hora de manejar las excepciones, 

En Python, try sirve para manejar errores y excepciones en tu código. Te permite "intentar" ejecutar instrucciones que podrían fallar (como dividir entre cero o leer un archivo inexistente) y definir qué debe hacer el programa si ocurre el fallo, evitando que el programa se cierre abruptamente.

```python

main():
    x = f1() #pueden tener excep pero dentro de las funciones, por lo tanto no metemos try 
    x + f2()
    try:
        descargar_en(carpeta)
    except carpeta_no_existe as e
        prtin(f"la carpeta {e.carpeta} no existe")

```


# Que pasa cuando testeamos

```python

descargar_en(Carpeta): #Si termina correctamente devuelve True, pero si sale mal, arroja CarpetaNoExiste

def test_puedo_descargar():
    carpte "Downloads"

with pytest.raises(CarpetaNoExiste)
    assert.descargar_en(carpeta) == True

```