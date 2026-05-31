# Unidad 2: Programación Orientada a Objetos (POO)

## 1. Conceptos Básicos
* **Clase (El Molde):** Es la plantilla teórica. Define qué datos y qué acciones tendrán los elementos que creemos (ej. `class Personaje:`).
* **Objeto (La Instancia):** Es la creación real en la memoria. Si la clase es el plano de un arma, el objeto es la espada ya forjada y lista para usar (ej. `mi_personaje = Personaje()`).

## 2. Anatomía de un Objeto
* **Atributos:** Son las variables internas del objeto (su estado o características). Ej: `vida`, `mana`, `inventario`.
* **Métodos:** Son las funciones que pertenecen a la clase (su comportamiento o acciones). Ej: `atacar()`, `agarrar_objeto()`.

## 3. La Identidad (`__init__` y `self`)
* **El Constructor (`__init__`):** Es el método que "da a luz" al objeto. Se ejecuta automáticamente al crearlo para asignarle sus valores iniciales.
* **El parámetro `self`:** Se traduce como "yo mismo". Es la etiqueta obligatoria que usa el objeto para referirse a sus propias cosas, asegurando que si un Personaje A recibe daño, no le baje la vida al Personaje B.

## 4. Los 4 Pilares de la POO
* **Abstracción:** Extraer solo las características y comportamientos de la vida real que son estrictamente necesarios para resolver nuestro problema (ej. en un juego de rol, de un personaje nos importa su vida y fuerza, no su color de pelo).
* **Encapsulamiento:** Ocultar y proteger las variables internas del objeto para que no se modifiquen desde afuera sin control. Se interactúa mediante métodos (ej. usar `recibir_danio()` en lugar de hacer `enemigo.vida = -500`).
* **Herencia:** Reciclar código creando clases "hijas" que absorben todo de una clase "padre", sumando solo lo nuevo. (Ej. `Mago` hereda atributos de `Personaje` pero suma `mana`).
* **Polimorfismo (Muchas formas):** La capacidad de que distintos objetos respondan al mismo método pero cada uno a su manera. (Ej. si llamo a `atacar()`, el Guerrero da un espadazo y el Mago lanza una bola de fuego).

## 5. Composición de Objetos
Es una alternativa (o complemento) a la herencia. En lugar de que una clase herede de otra, una clase **contiene** objetos de otras clases para delegarles tareas. 
* *Regla práctica:* Se usa cuando la relación es "Tiene un" (Ej: Un Auto *tiene un* Motor; Un Personaje *tiene un* Arma), a diferencia de la herencia que es "Es un" (Ej: Un Auto *es un* Vehículo).
* *Ventaja:* Permite armar sistemas modulares, como un personaje que puede intercambiar su espada por un arco en pleno juego simplemente cambiando el objeto que tiene guardado.

