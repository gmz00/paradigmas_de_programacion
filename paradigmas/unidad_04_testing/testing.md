# Unidad 4: Testing Automático (Pytest)

## 1. ¿Qué es el Testing Unitario?
Es una técnica donde aislamos la parte más chica posible de nuestro código (una "unidad", como un método o una función) y la ponemos a prueba de forma automática. 
El objetivo es verificar que, ante un escenario específico, el código devuelva exactamente el resultado matemático o lógico que esperamos. Nos salva de probar las cosas "a ojo" usando `print()`.

## 2. La Herramienta: Pytest
Es el estándar de la industria en Python para crear estas pruebas. No viene por defecto, se instala en el entorno virtual usando el gestor de paquetes (`uv add pytest`).

## 3. Las 3 Reglas de Oro de Pytest
Para que la herramienta funcione y encuentre nuestras pruebas, hay que cumplir reglas estrictas de escritura:

1. **Archivos separados:** Las pruebas no se mezclan con el código principal. Si tu código está en `personaje.py`, las pruebas van obligatoriamente en un archivo nuevo llamado `test_personaje.py`.
2. **El prefijo `test_`:** Pytest es ciego. Solo ejecuta los archivos que empiecen con `test_` y, dentro de esos archivos, solo ejecuta las funciones que también empiecen con la palabra `test_` (ej. `def test_area_del_circulo():`).
3. **La palabra `assert` (Afirmar):** Es el corazón del testing. Le dice a Python: *"Ejecutá este método y afirmo que el resultado tiene que ser ESTRICTAMENTE IGUAL (==) a este valor"*. Si da igual, el test pasa en verde. Si da distinto, el test falla en rojo y el programa avisa del error.

## 4. Estructura de un Test Unitario
Un test bien hecho siempre tiene tres pasos internos:
* **Preparación:** Importar la clase original e instanciar el objeto con datos de prueba (ej. `c = Circulo(2)`).
* **Ejecución:** Llamar al método que queremos probar (ej. `c.area()`).
* **Comprobación:** Usar `assert` para verificar el resultado.