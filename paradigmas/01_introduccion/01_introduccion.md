# Unidad 1: Fundamentos y Entorno de Trabajo

## Bloque A - Lenguajes de Programación

### 1. ¿Qué es programar?
Programar es el acto de dar instrucciones precisas e inequívocas a una computadora. No usamos lenguaje natural (español, inglés) porque es altamente ambiguo y depende del contexto. La computadora necesita reglas estrictas (sintaxis) donde cada instrucción signifique una y solo una cosa. El lenguaje de programación es el puente estandarizado entre nuestro razonamiento y el código binario (ceros y unos) que la máquina puede ejecutar.

### 2. Lenguajes Compilados vs. Interpretados
La principal diferencia radica en cómo se traduce nuestro código al idioma de la máquina:
*   **Compilados (ej. C, C++):** Un programa (el compilador) lee todo el código fuente de una vez y genera un archivo ejecutable autónomo.
    *   *Ventaja:* Ejecución extremadamente rápida.
    *   *Desventaja:* Tiempos de compilación largos; ante cualquier cambio mínimo, requiere recompilar todo el proyecto.
*   **Interpretados (ej. Python):** Un programa (el intérprete) lee y ejecuta el código fuente línea por línea en tiempo real.
    *   *Ventaja:* Desarrollo ágil; permite probar modificaciones en el código de forma instantánea.
    *   *Desventaja:* Ejecución más lenta en comparación con un lenguaje compilado.

### 3. Tipado Estático vs. Dinámico
Se refiere a cómo el lenguaje administra los tipos de datos en las variables de memoria:
*   **Tipado Estático:** Se debe declarar explícitamente el tipo de dato (entero, texto, booleano) al inicializar la variable. El programa detecta errores de tipo antes de la ejecución.
*   **Tipado Dinámico (Python):** No requiere declarar el tipo de dato. La variable se adapta automáticamente al valor asignado en el momento. Ofrece mayor velocidad de escritura, pero exige mayor control por parte del desarrollador para evitar operar con tipos incompatibles durante la ejecución.




## Bloque B - Paradigmas de Programación

### 1. ¿Qué es un Paradigma?
Un paradigma de programación **no es un lenguaje**, sino un enfoque, un estilo o una filosofía estructurada para resolver problemas informáticos. Un mismo lenguaje multiparadigma (como Python) permite programar utilizando diferentes enfoques según la necesidad del proyecto.

### 2. Los Grandes Paradigmas de la Materia

* **Paradigma Imperativo (Programación Estructurada):**
    * *Enfoque:* Se centra en el **CÓMO**. El programador detalla el paso a paso exacto para alcanzar el resultado.
    * *Estructura:* Separación estricta entre los datos (variables) y el comportamiento (funciones). 
    * *Base:* Utiliza asignaciones, condicionales (`if/else`) y ciclos (`while/for`). Es el paradigma clásico visto en Algoritmos.

* **Paradigma Orientado a Objetos (POO):**
    * *Enfoque:* Se centra en modelar la realidad definiendo a los **ACTORES** del problema.
    * *Estructura:* Une los datos y el comportamiento en una sola entidad lógica llamada **Objeto**.
    * *Dinámica:* El programa deja de ser una secuencia de pasos para convertirse en un ecosistema de objetos que interactúan entre sí enviándose mensajes (llamando a sus métodos).

* **Paradigma Funcional:**
    * Se basa en el uso de funciones matemáticas puras. Evita el cambio de estado y la mutabilidad de los datos (si un dato se crea, no se modifica, se genera uno nuevo).

* **Paradigma Lógico:**
    * Se basa en declarar hechos y reglas lógicas verdaderas. El programador no define el paso a paso, sino que le hace "preguntas" al motor lógico para que este deduzca la respuesta (ej. Prolog).




    ## Bloque C - Herramientas de la Industria (Parte 1)

### 1. Control de Versiones: Git vs. GitHub
Aunque suelen confundirse, cumplen roles muy diferentes en el desarrollo de software:
* **Git:** Es una herramienta local (corre en tu computadora). Es un Sistema de Control de Versiones. Funciona como una "máquina del tiempo" que registra los cambios en tus archivos, permitiéndote tener un historial detallado y volver a versiones anteriores si ocurre un error.
* **GitHub:** Es una plataforma de alojamiento en la nube. Funciona como un repositorio remoto (un "Google Drive" para programadores) donde subes tu historial de Git para tener respaldos, compartir tu código y colaborar con otros desarrolladores.

### 2. El Ciclo de Vida del Código (Comandos de Terminal)
El flujo de trabajo diario y secuencial para guardar y subir código es:
1.  `git clone [url]`: Descarga un repositorio completo desde GitHub a tu máquina local.
2.  `git add .`: "Prepara" (Stage) los cambios. Le indica a Git qué archivos nuevos o modificados van a formar parte del próximo guardado.
3.  `git commit -m "Mensaje"`: Confirma el guardado de forma local. Toma una "fotografía" del estado del código y le asigna un mensaje descriptivo para el historial.
4.  `git push`: Envía ("empuja") todos tus commits locales hacia el repositorio remoto en GitHub.



### 3. Entornos Virtuales y Dependencias
En proyectos reales rara vez se programa todo desde cero; se utilizan **dependencias** (librerías o paquetes externos).
* **El Problema Global:** Instalar dependencias globalmente en el sistema operativo genera conflictos, ya que distintos proyectos pueden requerir versiones incompatibles de una misma librería.
* **La Solución (Entornos Virtuales):** Son espacios o "burbujas" aisladas dentro de un proyecto. Permiten instalar paquetes específicos solo para ese directorio, sin afectar al resto del sistema.

### 4. El Gestor `uv`
`uv` es un administrador de paquetes y proyectos para Python extremadamente rápido (escrito en Rust). Se encarga de gestionar los entornos virtuales y la instalación de dependencias de forma automática.
* `pyproject.toml` / `uv.lock`: Son los archivos de configuración donde `uv` anota el "inventario" exacto de las dependencias y sus versiones para que cualquier otro programador pueda replicar el entorno idéntico.

### 5. Comandos Básicos de `uv`
* `uv init`: Inicializa un proyecto nuevo, creando la estructura base y los archivos de configuración.
* `uv add [nombre_paquete]`: Descarga e instala una nueva dependencia (ej. `pytest`), agregándola automáticamente al inventario del proyecto.
* `uv run [archivo.py]`: Ejecuta tu código Python asegurándose de utilizar el entorno virtual aislado del proyecto, en lugar del Python global del sistema operativo.




### 6. Profundización: Dependencias y el Ecosistema `uv`

#### ¿Qué es exactamente una Dependencia / Librería?
En la industria del software rara vez se programa todo desde cero absoluto. 
* **Librería (Paquete):** Es un conjunto de código prefabricado por otros desarrolladores que resuelve un problema específico y está disponible públicamente (ej: `pytest` para hacer testeos automáticos).
* **Dependencia:** Se le llama así cuando tu proyecto necesita ("depende de") esa librería externa para poder funcionar correctamente.

#### ¿Dónde vive `uv` y cómo se usa en la práctica?
Es vital separar el programa `uv` de la carpeta de tu trabajo práctico:
* **El programa global:** El motor de `uv` se instala a nivel de sistema operativo (Ubuntu). Tu computadora lo reconoce desde cualquier lugar.
* **El uso local:** Aunque sea global, los comandos SIEMPRE se deben ejecutar teniendo la terminal posicionada **adentro de la carpeta de tu proyecto** (usando el comando `cd`).

#### El Flujo Invisible: La carpeta `.venv` y la ejecución
* **Aislamiento:** Cuando estás en la carpeta de tu TP y ejecutás `uv add [libreria]`, el gestor no instala esa herramienta en tu sistema global. Crea una **carpeta oculta llamada `.venv`** dentro de tu proyecto y guarda todo ahí adentro. Tu Ubuntu se mantiene limpio.
* **Ejecución automática:** A diferencia de las herramientas antiguas de Python donde había que "prender" y "apagar" el entorno manualmente, `uv` lo automatiza. Al usar el comando `uv run [tu_archivo.py]`, el programa detecta la carpeta oculta `.venv`, entra a la burbuja temporalmente, usa las dependencias para ejecutar tu código y finaliza el proceso por su cuenta.