# Conceptos Avanzados de Python: Funcional en POO

## 1. Scope (El Alcance de las Variables)

El Scope define la "jurisdicción" o el tiempo de vida de una variable. Determina quién puede leerla y cuándo se borra de la memoria RAM.

* **Scope Global:** Variables definidas afuera de cualquier función. Son como las reglas del servidor en un juego (ej: gravedad, tiempo de ronda). Todo el código puede verlas y acceder a ellas en cualquier momento.
* **Scope Local:** Variables que nacen **adentro** de una función. Son como las balas de tu cargador en una ronda específica; cuando la ronda (función) termina de ejecutarse con el `return`, esas variables desaparecen de la memoria. Nadie desde afuera puede acceder a ellas.

**Ejemplo Práctico:**
```python
# --- SCOPE GLOBAL ---
multiplicador_danio = 1.5 # Todo el código lo puede leer

def calcular_tiro_a_la_cabeza(danio_base):
    # --- SCOPE LOCAL ---
    # La variable 'danio_total' solo existe acá adentro.
    danio_total = danio_base * multiplicador_danio 
    return danio_total

print(calcular_tiro_a_la_cabeza(100)) # Imprime 150

# Si intento usar la variable local desde afuera... ¡EXPLOTA!
# print(danio_total) # NameError: name 'danio_total' is not defined
```

## 2. Funciones de Orden Superior (Higher-Order Functions)

En Python, las funciones son "ciudadanos de primera clase". Esto significa que una función pesa en la memoria exactamente lo mismo que un número o un 
string. Por lo tanto, podés guardar una función en una variable, o pasarla como parámetro hacia otra función.

Una Función de Orden Superior es aquella que es capaz de recibir a otra función por parámetro (o devolver una función en su return).

**Ejemplo Práctico:**
```python

# 1. Funciones normales (Las acciones)
def atacar_con_cuchillo():
    return "Hiciste 50 de daño de cerca."

def disparar_ak47():
    return "Hiciste 120 de daño a distancia."

# 2. LA FUNCIÓN DE ORDEN SUPERIOR
# Fijate que recibe una 'accion' por parámetro, ¡y la ejecuta adentro agregándole los paréntesis ()!
def ejecutar_habilidad(accion_elegida):
    print("Preparando arma...")
    resultado = accion_elegida() # Ejecuta la función que le pasaron
    print(resultado)
    print("Habilidad terminada.")

# 3. La prueba de fuego
# Le pasamos la función disparar_ak47 SIN paréntesis. 
# Le estamos pasando "la receta", no estamos ejecutando la acción todavía.
ejecutar_habilidad(disparar_ak47)

```

## 3. Clausuras (Closures)

Una clausura es un truco de memoria de Python. Ocurre cuando una función "hija" (definida adentro de otra) recuerda y tiene acceso a las variables de su función "padre", **incluso después de que la función padre ya terminó de ejecutarse y desapareció de la memoria.**

Imaginalo como una mochila. La función hija se guarda en una variable, pero antes de irse, mete en su mochila los datos del entorno donde nació para usarlos más tarde. Es espectacular para crear configuraciones a medida sin tener que usar clases de POO enteras.



**Ejemplo Práctico:**
Vamos a armar un generador de configuraciones de daño para un juego.

```python
def configurar_arma(danio_base):
    # Esta es la función padre. Recibe el daño base y define la función hija.
    
    def calcular_hit(multiplicador_zona):
        # Esta es la función hija (la clausura). 
        # Utiliza el 'danio_base' de su padre, aunque el padre ya no esté.
        return danio_base * multiplicador_zona
    
    # El padre retorna la función hija SIN ejecutarla (sin paréntesis)
    return calcular_hit

# 1. Creamos las clausuras (las armas con su mochila de daño base)
ak47 = configurar_arma(36) # La AK47 nace con 36 en su mochila
awp = configurar_arma(115) # El AWP nace con 115 en su mochila

# En este punto, 'configurar_arma' ya murió, pero ak47 y awp recuerdan sus números.

# 2. Las usamos tiempo después pasándoles el multiplicador de zona (ej: 4x por headshot)
print("Headshot de AK47:", ak47(4)) # Imprime 144
print("Headshot de AWP:", awp(4))   # Imprime 460
```

## 4. Funciones Lambda (Anónimas)
Las funciones Lambda son el equivalente a un script de consola descartable: hacen una sola cosa matemática rápida, en una sola línea de código, y ni siquiera tienen nombre.

Se usan muchísimo como "parámetros de un solo uso" para las funciones de orden superior que vamos a ver en el siguiente bloque (map, filter, etc.).

**Estructura:**
lambda variables_de_entrada : operacion_a_devolver

**¿Por qué son útiles?**
Porque te ahorran definir funciones completas con def cuando solo necesitás hacer un cálculo de dos segundos. Mirá cómo la pasamos directo por parámetro a otra función:

```python 

# --- LA FORMA TRADICIONAL ---
def sumar_tradicional(a, b):
    return a + b

# --- LA FORMA LAMBDA ---
# Todo en una línea. La palabra "return" está implícita (no se escribe).
sumar_rapido = lambda a, b: a + b

# Se usan exactamente igual
print(sumar_tradicional(10, 5)) # Imprime 15
print(sumar_rapido(10, 5))      # Imprime 15

# ---SEGUNDO EJEMPLO ---
def calcular_dps(arma, formula_magica):
    return formula_magica(arma)

# Le pasamos la lógica matemática cruda y sin nombre directamente en el parámetro
dps_final = calcular_dps(100, lambda danio: danio * 1.5)

```

## 5. Herramientas Funcionales para Colecciones

Cuando tenemos listas o diccionarios con muchos datos (ej: un inventario de 100 armas o una lista de 10 enemigos), hacer un ciclo `for` para revisarlos uno por uno gasta muchas líneas de código. Python nos da cuatro herramientas de "Orden Superior" para procesar todo de un solo saque.

### A. `map()` (El Transformador)
Agarra una lista entera, le aplica una función matemática a **todos** sus elementos a la vez, y te devuelve una lista nueva con los resultados transformados.

* **Sintaxis:** `map(funcion, lista)`

```python
precios_base = [1000, 2500, 3200]

# Le aplicamos un lambda que suma el 21% de IVA a cada número de la lista
precios_con_iva = map(lambda p: p * 1.21, precios_base)

# map devuelve un objeto raro de memoria, así que lo forzamos a ser una lista normal
print(list(precios_con_iva)) # Imprime [1210.0, 3025.0, 3872.0]
```

# B. filter() (El Patovica)
Revisa una lista y evalúa cada elemento *con una función que debe dar True o False*. Si da True, el elemento pasa. Si da False, lo elimina de la nueva lista. Sirve para filtrar basura o buscar datos específicos.

Sintaxis: filter(condicion_logica, lista)
```python

vida_jugadores = [100, 0, 45, 0, 80]

# El patovica (lambda) solo deja pasar a los que tienen vida mayor a 0
jugadores_vivos = filter(lambda v: v > 0, vida_jugadores)

print(list(jugadores_vivos)) # Imprime [100, 45, 80] (Los ceros volaron)

```

# C all() (El Exigente)
No devuelve listas. Devuelve un único True o False.
Da True solamente si todos los elementos de la lista cumplen una condición (o si todos son verdaderos). Si hay un solo falso, te tira False.

```python

estado_servidores = [True, True, True, False] # Hay un server caído

# Preguntamos: ¿Están TODOS los servidores online?
if all(estado_servidores):
    print("El sistema funciona perfecto.")
else:
    print("Alarma: Hay al menos un servidor caído.") # Va a imprimir esto

```

# D any() (El Flexible)
Es el hermano relajado de all. Devuelve True si al menos uno de los elementos de la lista es verdadero. Solo da False si absolutamente todos son falsos.

```python

inventario_equipo = ["Pistola", "Cuchillo", "Humo", "Cuchillo"]

# Podemos combinar map/filter adentro de un any, o usar una "comprensión de lista"
# Preguntamos: ¿Hay AL MENOS UNA granada de humo en el equipo?
tiene_humo = any(arma == "Humo" for arma in inventario_equipo)

print(tiene_humo) # Imprime True, porque encontró una coincidencia

```
