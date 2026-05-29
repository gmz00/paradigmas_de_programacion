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
