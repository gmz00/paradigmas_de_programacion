# Módulo 0: Fundamentos Algorítmicos (Control de Flujo y Funciones)

Antes de pensar en arquitecturas, objetos o clases, todo programa de computadora se reduce a tres operaciones básicas: tomar decisiones (condicionales), repetir tareas (ciclos) y agrupar lógica para no repetir código (funciones). Este es el núcleo del paradigma imperativo sobre el cual se construyen los demás paradigmas.

---

## 1. Toma de Decisiones: Condicionales (`if`, `elif`, `else`)



Un programa lineal es aburrido y poco útil; siempre hace lo mismo. Los condicionales le dan "inteligencia" al código, permitiéndole bifurcar su camino dependiendo de los datos que reciba.

* **`if` (Si pasa esto...):** Evalúa una condición booleana (Verdadero/Falso). Si es verdadera, ejecuta el bloque de código que tiene adentro.
* **`elif` (O si pasa esto otro...):** Viene de "else if". Se usa para evaluar múltiples escenarios encadenados. Solo se evalúa si el `if` anterior fue falso. Podés poner todos los que quieras.
* **`else` (Si no pasó nada de lo anterior...):** Es el camino por descarte. No evalúa ninguna condición. Se ejecuta únicamente si todos los `if` y `elif` de arriba dieron falso.

```python
def evaluar_clima(temperatura):
    # La evaluación se hace en orden, de arriba hacia abajo.
    if temperatura > 30:
        return "Hace mucho calor, llevá agua."
    elif temperatura >= 15:
        # Solo llega acá si temperatura NO es mayor a 30
        return "El clima está agradable."
    elif temperatura > 0:
        return "Hace frío, llevá campera."
    else:
        # El descarte absoluto
        return "Punto de congelación."
```
---

## 2. Repetición de Tareas: Ciclos (`for` y `while`)

Los ciclos (o bucles) permiten ejecutar el mismo bloque de código múltiples veces. 

* **Ciclo `while` (Mientras):** Repite el código *mientras* una condición sea verdadera. Es peligroso porque, si la condición nunca se vuelve falsa, creás un "bucle infinito" que cuelga el programa. Se usa cuando **no sabés de antemano** cuántas veces vas a tener que repetir algo (ej: pedirle una contraseña al usuario hasta que la escriba bien).
* **Ciclo `for` (Para cada):** En Python, el `for` está diseñado específicamente para **recorrer colecciones** (listas, diccionarios, strings). Se usa cuando **sabés exactamente** cuántos elementos tenés. Es mucho más seguro que el `while`.


# Anexo: Disección profunda del ciclo `for`


Para entender el `for`, lo mejor es imaginar una **cinta transportadora de una fábrica** y a un operario parado al lado. 

La sintaxis completa siempre es: `for [variable_temporal] in [coleccion]:`

### 1. La Colección (`in coleccion`)
Es la cinta transportadora. Es la lista, el conjunto o el diccionario que ya existe en la memoria y que está lleno de elementos. La cinta transportadora tiene un principio y un final definidos.

### 2. La Variable Fantasma (La famosa `x`)
Acá está el secreto: esa variable (que suele llamarse `x`, `i`, o `elemento`) es simplemente la **mano del operario**. 

Cuando arranca el ciclo `for`, Python hace un trabajo invisible por vos:
1. Prende la cinta transportadora.
2. Agarra el **primer** elemento de la lista.
3. Lo guarda automáticamente adentro de esa variable `x`. (Es decir, hace `x = elemento_1` de forma invisible).
4. Ejecuta el código que pusiste adentro del ciclo usando esa `x`.
5. Cuando termina, tira lo que tenía en la mano, agarra el **segundo** elemento de la cinta, y vuelve a sobreescribir la misma variable `x`. (Ahora hace `x = elemento_2`).

La variable `x` es solo una **etiqueta temporal**. Es el objeto que tenés en la mano *en este preciso microsegundo* antes de pasar al siguiente. Nace cuando arranca el ciclo y muere cuando la cinta transportadora se queda vacía.

---

### El error de llamarla `x`

El gran problema es que en matemáticas nos acostumbramos a usar `x`. Pero en programación estructurada y Orientación a Objetos, llamar `x` a esa variable es una pésima práctica porque te quita todo el contexto.

La regla de oro para no perderte nunca más es usar **Plural para la colección** y **Singular para la variable temporal**.

```python
# 1. La cinta transportadora (plural)
notas_parciales = [7, 4, 9, 2]

# 2. MAL EJEMPLO: Usar 'x' o 'i' no te dice nada
for x in notas_parciales:
    print(x) # Si lees esto aislado, no sabés qué es 'x'

# 3. BUEN EJEMPLO: Singular in Plural
# Se lee como español puro: "Por cada nota en las notas_parciales..."
for nota in notas_parciales:
    
    # En la primera vuelta, 'nota' vale 7.
    # En la segunda vuelta, 'nota' vale 4. (Se sobreescribe sola).
    if nota >= 6:
        print(f"Aprobaste con {nota}")
    else:
        print(f"A recuperar ese {nota}")
```
---

### El `for` en la Orientación a Objetos

Cuando aplicamos esto a sistemas reales (como el monitoreo de los servicios de Paradigmas SAS), la cinta transportadora no trae números simples, trae **Objetos complejos**. 
La "mano" del `for` va a agarrar un objeto entero, con todos sus atributos y métodos, y lo va a meter en tu variable temporal. Esto te permite enviarle mensajes a cada objeto de forma individual.

```python
# Suponiendo que tenemos una clase ya instanciada
servicios_registrados = [api_web, base_de_datos, servidor_pagos]

# "Por cada servicio_actual en la lista de servicios_registrados..."
for servicio_actual in servicios_registrados:
    
    # La variable 'servicio_actual' asume la identidad de un objeto distinto
    # en cada vuelta de la rueda. Primero es la API, luego es la DB...
    
    # Como tenemos un objeto en la mano, podemos llamar a sus métodos
    if servicio_actual.esta_disponible() == False:
        print(f"Alerta: Hay un problema en {servicio_actual.nombre}")
```

---
## 3. Funciones: La máquina de procesar datos


A medida que un programa crece, copiar y pegar el mismo código en distintos lugares se vuelve insostenible. Si encontrás un error, tenés que ir a corregirlo a 20 lugares distintos. 
Para solucionar esto nacen las **Funciones**.

Una función es un bloque de código encapsulado que tiene un nombre, hace **una sola tarea específica**, y puede ser reutilizado infinitas veces. Pensalo como una máquina en una fábrica: le metés materia prima, la máquina hace su trabajo a puertas cerradas, y te devuelve un producto terminado.

### Anatomía de una Función
1. **Definición (`def`):** La palabra clave que le avisa a Python que vas a crear una función.
2. **Nombre:** Debe ser un verbo descriptivo (ej: `calcular_promedio`, no `prom`).
3. **Parámetros (La materia prima):** Son variables vacías que se ponen entre paréntesis. Le dicen al mundo externo: *"Para que yo pueda trabajar, necesito que me pases estos datos"*.
4. **El Cuerpo:** La lógica interna indentada (el engranaje de la máquina).
5. **Retorno (`return`):** Es el producto final. **No es lo mismo devolver que imprimir (`print`)**. Un `print` solo dibuja letras en la pantalla para el usuario; un `return` le entrega el dato real a la computadora para que el programa pueda seguir haciendo cálculos con él. Al ejecutar un `return`, la función termina inmediatamente.

```python
# 1. DEFINICIÓN
# 'precio' y 'descuento' son los PARÁMETROS (variables que esperan recibir un valor)
def aplicar_descuento(precio, descuento):
    
    # 2. CUERPO (La lógica interna)
    monto_a_restar = precio * (descuento / 100)
    precio_final = precio - monto_a_restar
    
    # 3. RETORNO
    # Devolvemos el dato crudo al sistema. NO usamos print() acá adentro.
    return precio_final

# 4. EJECUCIÓN (Llamada)
# 1000 y 20 son los ARGUMENTOS (los valores reales que le inyectamos a los parámetros)
resultado = aplicar_descuento(1000, 20)

# Recién acá, fuera de la función, decidimos qué hacer con ese resultado
print(f"El precio a pagar es: ${resultado}")
```

---

## 4. Diferencia clave: ¿Función o Método?

Como regla general en Python: **todos los métodos son funciones, pero no todas las funciones son métodos.**

* **Función:** Es independiente. Vive libre, suelta en el archivo. Solo puede trabajar con los datos que le pasás explícitamente a través de sus parámetros. Se llama por su nombre: `calcular_impuesto(100)`.
* **Método:** Es una función que **le pertenece a un objeto** (vive adentro de una `class`). Su superpoder es que tiene acceso automático al "Estado" (los atributos) de ese objeto gracias a la palabra clave `self`. Por lo tanto, no hace falta pasarle tantos parámetros, porque el método ya conoce a su propio objeto. Se llama usando un punto: `mi_paquete.calcular_impuesto()`.

```python
# --- 1. FUNCIÓN (Independiente) ---
# Necesita que le pasen todos los datos por parámetro, porque no conoce a nadie.
def saludar_usuario_independiente(nombre, rol):
    return f"Hola {nombre}, tu rol es {rol}."

print(saludar_usuario_independiente("Lautaro", "Admin"))


# --- 2. MÉTODO (Dependiente de un objeto) ---
class Usuario:
    def __init__(self, nombre, rol):
        self.nombre = nombre
        self.rol = rol
        
    # Esto es un método. Nace con el superpoder de 'self'.
    def saludar(self):
        # Como tiene 'self', ya sabe cómo se llama y qué rol tiene su propio objeto.
        # No necesita que le pasen esos datos por los paréntesis.
        return f"Hola {self.nombre}, tu rol es {self.rol}."

# Instanciamos el objeto
usuario_uno = Usuario("Lautaro", "Admin")

# Llamamos al método. Notá que los paréntesis están vacíos.
print(usuario_uno.saludar())
```


# Módulo 1: Fundamentos de Ciencias de la Computación

Este módulo establece las bases teóricas. Entender esto es fundamental en la ingeniería de software para poder elegir la herramienta correcta según el problema a resolver. No todos los lenguajes sirven para todo.

---

## 1. ¿Qué es la programación y los lenguajes formales?

Programar es, en esencia, darle instrucciones detalladas a una computadora para que cambie su estado interno y resuelva un problema. 

**¿Por qué no usamos lenguaje natural (español, inglés) para programar?**
El lenguaje humano está lleno de **ambigüedades**, sarcasmo, doble sentido y depende fuertemente del contexto. Si le decimos a una computadora "lavá los platos rápido", la máquina no sabe qué significa "rápido" (¿1 segundo? ¿10 minutos?) ni qué presión ejercer. 
Los **lenguajes formales** (como Python, Java, C) están diseñados bajo estrictas reglas matemáticas y sintácticas donde una instrucción significa una y solo una cosa. Eliminan cualquier margen de interpretación subjetiva.

---

## 2. Ejecución: Lenguajes Compilados vs. Interpretados

Para que el procesador entienda nuestro código, este debe traducirse a ceros y unos (código máquina). El *cuándo* y *cómo* se hace esta traducción define a estas dos grandes familias:

### Lenguajes Compilados (Ej: C, C++, Rust)
Un programa especial llamado **compilador** lee todo el código fuente de una vez y genera un archivo ejecutable nuevo (como un `.exe`). 
* **Ventajas:** Son extremadamente rápidos y eficientes en el consumo de recursos (la traducción ya se hizo). Ideales para videojuegos o software crítico.
* **Desventajas:** El tiempo de desarrollo es más lento (hay que compilar ante cada cambio) y el ejecutable depende del sistema operativo (un `.exe` no corre en Linux nativamente).

### Lenguajes Interpretados (Ej: Python, JavaScript)
Un programa llamado **intérprete** lee y ejecuta el código fuente línea por línea, en tiempo real.
* **Ventajas:** Desarrollo ágil, fácil de testear y multiplataforma (el mismo código corre en cualquier sistema con el intérprete instalado).
* **Desventajas:** Son más lentos en ejecución porque traducen "en vivo". 

---

## 3. Tipos de Datos: Tipado Estático vs. Dinámico

El tipado define cómo el lenguaje maneja las variables. Elegir uno u otro cambia la arquitectura de un proyecto.

### Tipado Estático (Ej: Java, C#)
El programador **debe declarar explícitamente** qué tipo de dato va a guardar una variable. Una vez declarada, no puede cambiar su naturaleza. Da mucha robustez a sistemas grandes (ej: bancos).

```java
// Ejemplo conceptual en Java
int edad = 25; 
// edad = "veinticinco"; // ESTO ROMPE EL PROGRAMA EN LA COMPILACIÓN
```

### Tipado Dinámico (Ej: Python, JavaScript)
El tipo de dato se determina y cambia sobre la marcha en tiempo de ejecución. Es más flexible y rápido de escribir, pero requiere buenos tests para evitar errores.

```python
# Ejemplo en Python
dato = 25          # Ahora es un número entero (int)
dato = "Lautaro"   # Ahora mutó dinámicamente a texto (string) sin error
```
---

## 4. ¿Qué es un Paradigma de Programación?

Un paradigma no es un lenguaje, es una **forma de pensar**, un conjunto de reglas para estructurar y resolver problemas en código.

1. **Paradigma Imperativo:** Te enfocás en el **CÓMO**. Le decís a la máquina el paso a paso exacto (`for`, `while`, `if`). Base algorítmica clásica.
2. **Paradigma Lógico:** Declarás hechos y reglas. El motor deduce las respuestas (ej: SQL, Prolog).
3. **Paradigma Funcional:** Todo es evaluación de funciones matemáticas puras. Las variables no mutan su valor. Ideal para procesamiento masivo de datos.
4. **Paradigma Orientado a Objetos (POO):** Modela el problema dividiéndolo en **Objetos**. Cada objeto guarda sus propios datos (estado) y sabe qué hacer con ellos (comportamiento). Es el estándar de la industria para sistemas complejos y trabajo en equipo.


# Módulo 2: El Corazón de la Orientación a Objetos (POO)

Este módulo es la piedra angular de la ingeniería de software moderna. La Programación Orientada a Objetos no es solo escribir código, es una **forma de modelar la realidad**. En lugar de pensar en el programa como una lista de tareas secuenciales, lo pensamos como una comunidad de pequeños entes (objetos) que colaboran entre sí enviándose mensajes.

---

## 1. Principio Fundamental y Estructuración

El principio fundamental de la POO es la **Separación de Responsabilidades** (o Encapsulamiento). 
Un programa estructurado en objetos delega el trabajo. En lugar de tener una función gigante central que controle todo el sistema, distribuimos la inteligencia. Cada objeto es un "experto" en su propio dominio, conoce sus propias reglas y se protege a sí mismo de que el resto del sistema lo use mal.

---

## 2. Clases vs. Objetos: El Molde y la Instancia

Es vital no confundir estos dos conceptos:

* **La Clase (El Molde):** Es el plano, el diseño teórico. Define qué características y habilidades va a tener algo, pero no ocupa espacio real en la memoria ni representa un elemento físico. (Ej: La idea abstracta de un "Paquete").
* **El Objeto (La Instancia):** Es la materialización de esa clase. Es un ente real, construido a partir del molde, que vive en la memoria de la computadora con valores únicos. (Ej: Una caja física de 5 kilos que va a Campana).

El acto de agarrar el molde y crear un objeto real se llama **Instanciar**.

---

## 3. Estado, Comportamiento y el Constructor

Todo objeto tiene dos características fundamentales que definen su existencia:

1. **El Estado (Atributos):** Es lo que el objeto **sabe** o **tiene**. Son variables internas que guardan sus características en un momento dado (su peso, su destino, su precio).
2. **El Comportamiento (Métodos):** Es lo que el objeto **sabe hacer**. Son funciones internas que le permiten al objeto calcular cosas, alterar su propio estado o interactuar con otros.

### El Constructor (`__init__`)
Para que un objeto nazca con un "Estado" válido desde el primer milisegundo, usamos el constructor. Es el primer método que se ejecuta automáticamente al instanciar una clase. Su trabajo exclusivo es inicializar los atributos necesarios para que el objeto tenga sentido.

```python
class Paquete:
    # 1. El Constructor: Inicializa el estado del objeto al nacer
    def __init__(self, destino, peso):
        self.destino = destino
        self.peso = peso
        self.estado_envio = "Pendiente" # Estado por defecto
        
    # 2. El Comportamiento: Lo que el objeto sabe hacer
    def calcular_costo(self):
        precio_base = 500
        return precio_base + (self.peso * 100)
    
    def despachar(self):
        self.estado_envio = "En Camino"

# Instanciamos (creamos) dos objetos distintos usando el mismo molde
paquete_uno = Paquete("Capital Federal", 2.5)
paquete_dos = Paquete("Córdoba", 10.0)
```


## 4. Polimorfismo e Interfaces

El Polimorfismo (del griego "muchas formas") es el concepto más poderoso de la POO. Es la capacidad que tiene el sistema de tratar a distintos tipos de objetos de la misma manera, siempre y cuando todos entiendan el mismo "mensaje".

**La Interfaz** es el contrato. Es el conjunto de mensajes (métodos) a los que un objeto se compromete a responder. 
En Python (a diferencia de lenguajes de tipado estático como Java), el polimorfismo se logra a través del *Duck Typing* ("Si camina como pato y hace cuac, es un pato"). Al sistema principal no le importa de qué clase exacta es el objeto; solo le importa que tenga el método que necesita llamar.

**Ejemplo práctico:** Si tenés un sistema que calcula totales, le podés pasar un objeto `PaqueteEstandar`, un `PaqueteInternacional` o un `SobreDeCartas`. Mientras todos tengan el método `.calcular_costo()`, el sistema principal los procesa usando el mismo código, sin usar ni un solo `if` para preguntar qué tipo de objeto son.

```python
# Tenemos dos clases distintas, pero ambas respetan la misma "Interfaz": 
# ambas tienen el método 'calcular_costo()'

class ServicioWeb:
    def esta_disponible(self):
        return True # Lógica compleja de red

class BaseDeDatos:
    def esta_disponible(self):
        return False # Lógica compleja de base de datos

# POLIMORFISMO EN ACCIÓN:
# Esta función no sabe ni le importa de qué clase es el objeto 'servicio'.
# Solo asume que, sea lo que sea, sabe responder al mensaje 'esta_disponible()'.
def auditar_servicio(servicio):
    if servicio.esta_disponible():
        print("El servicio funciona correctamente.")
    else:
        print("Alerta: El servicio está caído.")

# Le pasamos objetos totalmente distintos y la función no se rompe
api = ServicioWeb()
db = BaseDeDatos()

auditar_servicio(api)
auditar_servicio(db)
```

## Anexo: El Poder del Polimorfismo al Detalle



El polimorfismo es uno de los pilares más importantes de la Orientación a Objetos. Entenderlo marca la diferencia entre un código rígido y frágil, y un código profesional y escalable.

---

**1. El Concepto y la Analogía**

La palabra viene del griego: *poli* (muchas) y *morfos* (formas). En POO, significa que **distintos objetos pueden responder al mismo mensaje (llamar al mismo método), pero cada uno lo resuelve a su propia manera**.

**La analogía del Control Remoto:**
Imaginate que tenés un control con un botón universal de "Play".
* Si le apuntás al equipo de música y apretás "Play", empieza a sonar una canción.
* Si le apuntás a la consola de videojuegos y apretás "Play", arranca un juego.
* Si le apuntás al televisor y apretás "Play", arranca una película.

A vos (el sistema principal) no te importa **cómo** funciona por dentro cada aparato ni qué circuitos usa. Vos solo sabés que si le mandás el mensaje "Play", el aparato sabe exactamente qué hacer. Eso es polimorfismo puro.

---

**2. El "Duck Typing" en Python**

En lenguajes estrictos (como Java), para que haya polimorfismo, las clases tienen que firmar un contrato formal y explícito avisando que van a compartir un comportamiento.

En Python el sistema es mucho más flexible y utiliza un concepto llamado **Duck Typing** (Tipado de Pato). La regla dice: *"Si camina como un pato y hace cuac como un pato, entonces a mi sistema no le importa de qué clase es: lo trato como a un pato"*.

Esto significa que para que dos objetos sean polimórficos en Python, **lo único que necesitan es tener un método que se llame exactamente igual** y que reciba los mismos parámetros. Nada más.

---

**3. El Problema: Código rígido (Sin Polimorfismo)**

Imaginemos un sistema de ventas que procesa pagos. Si no usamos polimorfismo, el código central tiene que andar preguntando (usando muchos `if`) qué tipo de objeto tiene enfrente para saber cómo tratarlo. 

Esto rompe una regla fundamental del diseño: si el mes que viene la empresa quiere agregar pagos con Criptomonedas, el programador tiene que ir a modificar el núcleo del sistema y agregar otro `elif`. Tocar el código central siempre trae riesgo de romper algo que ya funcionaba.

```python
# MALA PRÁCTICA: El sistema central sabe demasiado y está lleno de if/elif

class PagoTarjeta:
    def procesar_visa(self, monto):
        print(f"Cobrando ${monto} con Visa...")

class PagoEfectivo:
    def cobrar_billetes(self, monto):
        print(f"Recibiendo ${monto} en caja física...")

def procesar_compra(metodo_pago, monto):
    # El sistema tiene que andar adivinando la clase exacta del objeto
    # para saber qué método específico tiene que llamar.
    if type(metodo_pago) is PagoTarjeta:
        metodo_pago.procesar_visa(monto)
    elif type(metodo_pago) is PagoEfectivo:
        metodo_pago.cobrar_billetes(monto)
```

---

**4. La Solución: Delegar la responsabilidad (Con Polimorfismo)**

Al aplicar polimorfismo, el sistema central se vuelve "ciego" e ignorante. Ya no le importa qué tipo de objeto le pasan. Solo asume que todos los métodos de pago (sean tarjetas, efectivo o cripto) son lo suficientemente inteligentes como para tener un método estándar llamado `.cobrar()`.

```python
# BUENA PRÁCTICA: Polimorfismo y Duck Typing en acción

class PagoTarjeta:
    # 1. Respetamos la Interfaz (El método se llama 'cobrar')
    def cobrar(self, monto):
        print(f"Cobrando ${monto} con Visa, contactando al banco...")

class PagoEfectivo:
    # 2. Respetamos la Interfaz (El método se llama 'cobrar')
    def cobrar(self, monto):
        print(f"Recibiendo ${monto} en caja física, abriendo cajón...")

class PagoCripto:
    # 3. Agregamos uno nuevo súper fácil
    def cobrar(self, monto):
        print(f"Transfiriendo ${monto} en USDT a la wallet...")

# --- EL NÚCLEO DEL SISTEMA ---
def procesar_compra(metodo_pago, monto):
    # A la función no le importa la clase ni cómo lo hace. 
    # Solo le manda el mensaje universal "cobrar" y el objeto se encarga.
    metodo_pago.cobrar(monto)

# Probando la magia:
tarjeta = PagoTarjeta()
efectivo = PagoEfectivo()
cripto = PagoCripto()

procesar_compra(tarjeta, 1000)
procesar_compra(efectivo, 1000)
procesar_compra(cripto, 1000)
```

**¿Por qué esto es considerado "magia" en la industria?**
Porque si mañana te piden agregar el sistema de MercadoPago, tu función principal `procesar_compra` **no se toca en absoluto**. Simplemente creás la clase nueva `MercadoPago` con su propio método `cobrar()`, se la pasás a la función, y todo funciona de inmediato. 

Tu código quedó **abierto a la extensión** (podés sumar métodos de pago infinitos), pero **cerrado a la modificación** (no tenés que alterar tu función central jamás).

## 5. Herencia

La Herencia es el mecanismo para crear jerarquías y **reutilizar código**. Te permite crear una clase nueva basada en una clase existente, adquiriendo automáticamente todos sus atributos y métodos.

* **Clase Padre (Superclase):** Contiene la lógica general y compartida.
* **Clase Hija (Subclase):** Hereda lo del padre, pero puede agregar cosas nuevas o **sobrescribir** (modificar) el comportamiento de los métodos heredados para hacerlos más específicos.

Para conectar el constructor del hijo con el del padre, en Python usamos la función `super()`.

```python
# Clase Padre
class Paquete:
    def __init__(self, destino, peso):
        self.destino = destino
        self.peso = peso
        
    def calcular_costo(self):
        return self.peso * 100

# Clase Hija (Hereda de Paquete)
class PaqueteExpress(Paquete):
    def __init__(self, destino, peso, tiempo_maximo):
        # super() llama al constructor del padre para que haga su parte
        super().__init__(destino, peso)
        # Agregamos un atributo exclusivo de la hija
        self.tiempo_maximo = tiempo_maximo 
        
    # Sobrescribimos el método del padre para cambiar el comportamiento
    def calcular_costo(self):
        costo_base = super().calcular_costo() # Traemos el cálculo original
        return costo_base + 5000              # Le sumamos un recargo de urgencia
```

# Módulo 3: Colecciones y Herramientas Funcionales

En el mundo real, los objetos rara vez trabajan solos. Un sistema necesita manejar listas de usuarios, conjuntos de permisos o catálogos de productos. Para agrupar y manipular estos objetos de forma eficiente, usamos estructuras de datos (colecciones) y herramientas funcionales.

---

## 1. Estructuras de Datos (Colecciones)

Python nos ofrece cuatro colecciones nativas principales. Elegir la correcta depende de qué vamos a hacer con esos datos:

* **Listas (`list`):** Colecciones ordenadas y mutables (se pueden modificar). Permiten elementos duplicados. Son el "caballo de batalla" estándar. Se definen con corchetes `[]`.
* **Tuplas (`tuple`):** Colecciones ordenadas pero **inmutables** (no se pueden modificar una vez creadas). Se usan para proteger datos que no deben cambiar nunca durante la ejecución (ej: coordenadas geográficas). Se definen con paréntesis `()`.
* **Conjuntos (`set`):** Colecciones desordenadas y mutables, pero **no permiten elementos duplicados**. Son súper eficientes matemática y lógicamente para verificar si un elemento existe (búsquedas rapidísimas). Se definen con llaves `{}`.
* **Diccionarios (`dict`):** Colecciones mutables que guardan los datos en pares de **Clave-Valor**. Son ideales cuando necesitamos buscar un objeto específico a partir de un identificador único (como buscar un usuario por su DNI). Se definen con llaves y dos puntos `{clave: valor}`.

```python
# Lista (Mutable, ordenada, con duplicados)
precios = [100, 250, 100, 500]
precios.append(300)

# Tupla (Inmutable, ordenada)
coordenadas_gps = (-34.6037, -58.3816)
# coordenadas_gps[0] = -35.0 # ESTO TIRARÍA UN ERROR

# Conjunto / Set (Sin orden, sin duplicados)
ids_procesados = {101, 102, 103, 101, 101}
print(ids_procesados) # Imprime: {101, 102, 103} (limpia los repetidos solos)

# Diccionario (Clave-Valor)
usuarios = {
    "dni_123": "Lautaro",
    "dni_456": "Marta"
}
nombre = usuarios["dni_123"] # Búsqueda ultra rápida por clave
```

## 2. El Scope (Alcance de las variables)

El Scope define en qué partes del programa una variable "existe" o está viva. 
* **Scope Local:** Si creás una variable adentro de una función o método, esa variable nace y muere ahí adentro. El resto del programa no tiene idea de que existe.
* **Scope Global:** Si creás una variable suelta en el archivo, fuera de cualquier función, todo el mundo puede verla. (En POO, tratamos de evitar las variables globales para mantener el encapsulamiento).

```python
impuesto_global = 0.21 # Scope Global: Todo el archivo lo ve

def calcular_total(precio):
    # 'precio' y 'total' tienen Scope Local.
    # Nacen cuando se llama a la función y mueren cuando termina el return.
    total = precio + (precio * impuesto_global)
    return total

# print(total) # ESTO TIRA ERROR: 'total' no existe fuera de la función.
```

## 3. Funciones de Orden Superior, Lambdas y Clausuras

Acá es donde tomamos prestado el poder del paradigma funcional.

### Funciones de Orden Superior
En Python, las funciones son "ciudadanos de primera clase" (son objetos). Esto significa que podés guardar una función adentro de una variable, o pasar una función como parámetro a otra función. Una función que recibe o devuelve otra función se llama **Función de Orden Superior**.

### Funciones Lambda
Son funciones anónimas, de una sola línea, de usar y tirar. Se usan cuando necesitás una función matemática rápida para pasarla como parámetro a una función de orden superior, y no querés gastar líneas de código definiéndola con `def`.
**Sintaxis**
lambda [parametro] : [lo_que_queres_que_devuelva]
 
```python
# 1. Función tradicional (ocupa 2 líneas, tiene nombre, tiene 'return')
def sumar_diez(numero):
    return numero + 10

# 2. Función Lambda (ocupa 1 línea, no tiene nombre, el 'return' es invisible)
lambda numero: numero + 10
```

### Clausuras (Closures)
Una clausura ocurre cuando una función "padre" devuelve una función "hija", y esta función hija **recuerda** las variables del entorno donde fue creada, incluso después de que la función padre ya terminó de ejecutarse. Es como si la función hija se llevara una "foto" de las variables en la mochila.

```python
# Clausura (Closure)
def creador_de_saludos(saludo_base):
    # Esta es la función hija
    def saludar(nombre):
        # La hija RECUERDA la variable 'saludo_base' del padre
        return f"{saludo_base}, {nombre}!"
    
    return saludar # Devolvemos la función entera, no la ejecutamos

# Instanciamos la clausura
saludo_formal = creador_de_saludos("Buen día estimado")
saludo_informal = creador_de_saludos("Qué onda")

# La función hija recuerda cómo fue configurada
print(saludo_formal("Lautaro"))   # Imprime: Buen día estimado, Lautaro!
print(saludo_informal("Lautaro")) # Imprime: Qué onda, Lautaro!
```

## 4. Herramientas Funcionales (`map`, `filter`, `all`, `any`)



En la POO moderna, no usamos un `for` para recorrer una lista si podemos evitarlo. Preferimos un enfoque **declarativo** (decir *qué* queremos hacer) en lugar de imperativo (decir *cómo* hacerlo paso a paso). Para eso usamos funciones de orden superior nativas de Python que reciben una colección y una función lambda:

* **`map(lambda, coleccion)`:** Transforma. Agarra cada elemento de la colección, le aplica la función lambda y devuelve una colección nueva con los resultados. La lista resultante tiene el mismo tamaño que la original.
**Sintaxis**
map( [Función_Transformadora], [Colección] )

* **`filter(lambda, coleccion)`:** Filtra. Agarra cada elemento, le aplica la función lambda (que debe devolver True o False). Si da True, se lo queda; si da False, lo descarta. La lista resultante suele ser más chica.
**Sintaxis**
filter( [Función_Jueza], [Colección] )

* **`all(coleccion)`:** Evalúa. Devuelve `True` **solamente si todos** los elementos de la colección son verdaderos (o cumplen una condición). Es un "Y" lógico estricto.
**Sintaxis**
all( [Colección_de_booleanos] )

* **`any(coleccion)`:** Evalúa. Devuelve `True` **si al menos uno** de los elementos es verdadero. Es un "O" lógico.
**Sintaxis**
any( [Colección_de_booleanos] )

```python
class Servicio:
    def __init__(self, nombre, disponible):
        self.nombre = nombre
        self.disponible = disponible

servicios = [
    Servicio("Web", True),
    Servicio("Base de Datos", False),
    Servicio("API", True)
]

# MAP: Extraer solo los nombres de todos los servicios
# (map devuelve un iterador, lo convertimos a list para verlo)
nombres = list(map(lambda s: s.nombre, servicios))
# Resultado: ['Web', 'Base de Datos', 'API']

# FILTER: Quedarnos solo con los servicios que están disponibles
servicios_activos = list(filter(lambda s: s.disponible == True, servicios))
# Resultado: Una lista con 2 objetos (Web y API)

# ALL: ¿Están TODOS los servicios disponibles?
# Mapeamos a booleanos primero, luego usamos all()
estados = map(lambda s: s.disponible, servicios)
todo_ok = all(estados) # Devuelve False (porque la DB está caída)

# ANY: ¿Hay AL MENOS UN servicio funcionando?
estados = map(lambda s: s.disponible, servicios)
alguno_ok = any(estados) # Devuelve True
```


# Módulo 4: Robustez y Manejo de Errores

En el desarrollo de software, las cosas van a fallar. La diferencia entre un código de estudiante y un código profesional es cómo el sistema reacciona ante esas fallas. 

---

## 1. Tipos de Fallas: Sintácticas vs. Lógicas

* **Errores Sintácticos (Tiempo de compilación/parseo):** Ocurren cuando escribimos mal el código (nos falta una coma, un paréntesis o escribimos mal una palabra clave). Son inofensivos para el sistema porque el programa ni siquiera arranca. Te avisa antes de jugar.
* **Errores Lógicos (Tiempo de ejecución):** La sintaxis está perfecta, el programa arranca, pero la lógica de negocio se rompe (ej: dividir por cero, buscar en una lista vacía, o un usuario con saldo negativo). Son los más peligrosos (bugs), porque el programa sigue corriendo y puede guardar datos corruptos.

---

## 2. El Peligro del "Fallo Silencioso"

Una mala práctica clásica es devolver valores "mágicos" cuando hay un error lógico. Por ejemplo, si una función busca un número par y no encuentra ninguno, devolver un `0`, un `-1` o un `False`.

**¿Por qué está mal?**
Porque el sistema que llamó a la función no sabe que ocurrió un error. Toma ese `0` pensando que es un dato válido, lo usa para hacer cálculos y lo guarda en la base de datos. El programa va a explotar cinco pasos más adelante, haciendo casi imposible rastrear el origen real del problema. 

La regla de oro es: **Es preferible que un programa aborte su ejecución a que continúe operando con datos basura.**

---

## 3. Las Excepciones como Objetos



Para evitar los fallos silenciosos, la POO utiliza **Excepciones**. Una excepción es una "bengala de emergencia". Cuando algo sale mal, el programa detiene su flujo normal inmediatamente.

Fiel al paradigma, **los errores también son objetos**. 
Python trae un molde de fábrica llamado `Exception`. Sin embargo, lanzar un error genérico es una mala práctica porque no da detalles del problema. Lo correcto es aplicar **Herencia** para crear nuestros propios tipos de error, dándoles nombres descriptivos para nuestro modelo de negocio.

```python
# Creamos una clase de error propia heredando de la clase madre Exception.
# El 'pass' indica que no agregaremos métodos nuevos, solo queremos el nombre distintivo.
class SaldoInsuficienteError(Exception):
    pass

class MontoNegativoError(Exception):
    pass
```

## 4. Lanzar errores: La instrucción `raise` (Validación en el Dominio)

La palabra reservada `raise` se usa para instanciar y detonar la excepción. Su trabajo es frenar la ejecución de la función al instante; las líneas de código que están por debajo del `raise` jamás se ejecutan.

**¿Dónde se usa el `raise`?**
Siempre va **adentro de la clase o función** que maneja la lógica (el Dominio). La clase es la "experta" en sus propios datos, por lo que es su responsabilidad protegerse y negarse a operar si los datos son inválidos o rompen una regla de negocio.

```python
class CuentaBancaria:
    def __init__(self, saldo_inicial):
        self.saldo = saldo_inicial
        
    def extraer(self, monto):
        # 1. Validamos precondiciones de datos
        if monto <= 0:
            # Instanciamos el objeto de error y lo lanzamos
            raise MontoNegativoError("El monto a extraer debe ser mayor a cero.")
            
        # 2. Validamos reglas de negocio
        if monto > self.saldo:
            raise SaldoInsuficienteError("No tenés fondos suficientes para esta operación.")
            
        # 3. Si todo está bien, alteramos el estado (esta línea no se ejecuta si hubo un raise)
        self.saldo -= monto
        return self.saldo
```


## 5. Atrapar errores: El bloque `try / except` (Manejo en la Interfaz)



Si lanzamos un `raise` y nadie lo ataja, el programa explota (crash) y el usuario ve letras rojas en la pantalla. Para evitar esto, usamos el bloque `try / except`, que funciona como una red de seguridad.

* **`try` (Intentar):** Envuelve el código peligroso. Le dice al programa: "Intentá ejecutar esto, pero estate atento porque puede volar una excepción".
* **`except` (Excepto que):** Es la red. Si el bloque `try` detona un error, la ejecución salta inmediatamente al `except`. Acá decidimos qué hacer (ej: mostrar un cartel amigable al usuario, registrar el error en un log, o intentar de nuevo).

**¿Dónde se usa el `try / except`?**
A diferencia del `raise`, el `try/except` **NO** va en la lógica interna de los objetos. Va en las capas más altas del programa (la Interfaz, el menú principal, o el bloque que lee archivos). Las clases lanzan los problemas, las interfaces los atajan y se los comunican al usuario.

```python
def menu_cajero_automatico():
    mi_cuenta = CuentaBancaria(1000)
    print("--- Bienvenido al Cajero ---")
    
    # Envolvemos la acción en el try
    try:
        nuevo_saldo = mi_cuenta.extraer(2000)
        print(f"Extracción exitosa. Su nuevo saldo es: ${nuevo_saldo}")
        
    # Atajamos errores específicos y los traducimos a mensajes amigables
    except SaldoInsuficienteError as error:
        print(f"Operación rechazada: {error}")
        
    except MontoNegativoError as error:
        print(f"Error de tipeo: {error}")
        
    # El programa no se cerró de golpe, llegó hasta el final elegantemente
    print("Gracias por usar nuestro banco.")

menu_cajero_automatico()
```

# Módulo 5: Ecosistema y Calidad de Software

Escribir buen código orientado a objetos es solo la mitad del trabajo. La otra mitad es asegurar que ese código no se pierda, que otras personas puedan ejecutarlo en sus máquinas sin errores, y que los cambios futuros no rompan lo que hoy funciona. Para eso usamos el ecosistema de desarrollo.

---

## 1. Control de Versiones: Git vs. GitHub

Es un error común confundir estas dos herramientas; son cosas distintas que trabajan en equipo.

* **Git (El motor local):** Es un software que corre en tu terminal (Ubuntu, Windows, etc). Funciona como una máquina del tiempo para tu código. En lugar de guardar archivos como `tp_final_v2_ahorasi.py`, Git saca "fotos" (commits) del estado exacto de tu proyecto. Te permite volver atrás si rompés algo y ramificar el trabajo para probar ideas sin afectar el código principal.
* **GitHub (La nube):** Es una plataforma web (un servicio de alojamiento) donde subís las bases de datos de Git. Sirve para tener un respaldo en internet, para que el profesor pueda corregir tu código remotamente, o para que un equipo de 50 desarrolladores trabaje sobre el mismo proyecto sincronizando sus cambios.

---

## 2. Gestión de Dependencias y Entornos Virtuales (`uv`)

Cuando programás en Python, muchas veces usás código que escribió otra persona (librerías externas como `pytest` o `pandas`). El problema es que el Proyecto A puede necesitar la versión 1.0 de una librería, y el Proyecto B la versión 2.0. Si instalás todo globalmente en tu computadora, los proyectos van a chocar y romperse.

**La solución: Entornos Virtuales (`.venv`)**
Un entorno virtual es una burbuja aislada. Le dice a Python: *"Para este proyecto, instalá y usá las librerías solo adentro de esta carpeta, sin tocar el resto del sistema operativo"*.

Para gestionar esto usamos **`uv`**, que es un administrador de paquetes moderno y extremadamente rápido. `uv` se encarga de leer archivos de configuración (como `pyproject.toml` o `uv.lock`) e instalar las versiones exactas que tu proyecto necesita para funcionar.

```python
# Comandos esenciales de terminal para usar 'uv' en un proyecto:

# 1. Inicia un proyecto nuevo (crea el pyproject.toml base)
uv init

# 2. Crea la burbuja (el entorno virtual) en la carpeta oculta .venv
uv venv

# 3. Agrega una librería externa al proyecto (ej: pytest)
uv add pytest

# 4. Ejecuta un comando DENTRO de la burbuja (para usar las librerías correctas)
uv run pytest test_archivo.py
```

## 3. Testing Automatizado: ¿Qué es y por qué es vital?

La forma *amateur* de probar si un código funciona es poner un montón de `print()`, ejecutar el programa, mirar la terminal y decir *"ah, sí, dio 15, está bien"*. 
Esto no escala. Si el sistema tiene 500 funciones, no podés revisar la terminal a mano cada vez que hacés un cambio para ver si rompiste algo viejo.

El **Testing Automatizado** consiste en escribir pequeños programas cuyo único propósito es probar a tu programa principal. Si hacés un cambio en el código y corrés los tests, en 2 segundos la computadora te confirma si todo sigue funcionando (Verde) o si acabás de introducir un bug (Rojo).

---

## 4. Testing Unitario con `pytest`

El testing unitario prueba la unidad más pequeña de código posible (un solo método o una sola clase) de forma aislada. En Python, el estándar de la industria para esto es la librería `pytest`.

La estructura de un test unitario siempre tiene 3 pasos mentales (patrón *Arrange, Act, Assert*):
1. **Preparar (Arrange):** Instanciar los objetos necesarios y preparar los datos de prueba.
2. **Actuar (Act):** Llamar al método que queremos testear.
3. **Afirmar (Assert):** Comprobar científicamente que el resultado obtenido es idéntico al resultado que esperábamos.

### A. Testeando el "Camino Feliz" (`assert`)
Es cuando probamos que el código hace lo que tiene que hacer cuando los datos de entrada son correctos. Usamos la palabra clave `assert`, que significa "afirmo que esto es verdad". Si la afirmación es falsa, el test falla.

```python
import pytest
from mi_codigo import CalculadoraEnvios # Suponiendo que importamos nuestra clase

def test_calcular_costo_envio_estandar_calcula_correctamente():
    # 1. Preparar: Instanciamos el objeto con datos conocidos
    calculadora = CalculadoraEnvios(precio_base=500)
    peso_paquete = 2.0
    
    # 2. Actuar: Ejecutamos el método a probar
    resultado_obtenido = calculadora.calcular_costo(peso_paquete)
    
    # 3. Afirmar: Comparamos. Si 500 + (2 * 100) es 700, el test pasa (Verde).
    resultado_esperado = 700.0
    assert resultado_obtenido == resultado_esperado
```

### B. Testeando el "Camino Triste" (Excepciones)
Un sistema robusto también debe testearse asegurando que las alarmas suenen cuando tienen que sonar. No podemos usar un `assert` normal porque la función explotaría antes de llegar a evaluarlo.
Usamos un **Gestor de Contexto** (`with pytest.raises(...)`). Le decimos a Pytest que se ponga el traje antibombas porque estamos esperando que nuestro código detone un error específico. Si el error detona, el test pasa exitosamente.

```python
import pytest
from mi_codigo import CalculadoraEnvios, PesoInvalidoError

def test_calcular_costo_con_peso_negativo_lanza_error():
    # 1. Preparar
    calculadora = CalculadoraEnvios(precio_base=500)
    peso_trampa = -5.0
    
    # 2 y 3. Actuar y Afirmar al mismo tiempo usando el gestor de contexto
    # Le avisamos a pytest qué excepción exacta debe esperar
    with pytest.raises(PesoInvalidoError):
        
        # Ejecutamos la acción prohibida. 
        # Si el método lanza PesoInvalidoError, el test pasa (Verde).
        # Si el método no lanza nada y devuelve un cálculo, el test falla (Rojo).
        calculadora.calcular_costo(peso_trampa)
```
