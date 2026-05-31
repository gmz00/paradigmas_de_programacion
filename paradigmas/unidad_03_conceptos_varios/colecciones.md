# Unidad 3: Colecciones de Datos

## 1. ¿Qué son las Colecciones?
Son estructuras que nos permiten guardar múltiples datos (u objetos) adentro de una sola variable. En lugar de tener `enemigo1`, `enemigo2` y `enemigo3`, tenemos una sola caja llamada `enemigos` que los contiene a todos.
*(Nota: En Python no existen los "Vectores" tradicionales de tamaño fijo que se ven en otros lenguajes; usamos Listas, que son dinámicas y más flexibles).*

## 2. Las 4 Estructuras Nativas de Python

* **Listas `[ ]`:** Son ordenadas (el primer elemento es el 0) y **mutables** (podés agregar, borrar o cambiar cosas). 
  * *Uso ideal:* El inventario de un personaje (entra y sale equipo constantemente).
* **Tuplas `( )`:** Son ordenadas pero **inmutables**. Una vez que la creás, no se puede modificar nunca más. 
  * *Uso ideal:* Las coordenadas `(X, Y)` del punto de respawn del mapa. Si nadie debe alterarlo por error, va en una tupla.
* **Conjuntos / Sets `{ }`:** No tienen orden (no podés pedir "el elemento 0") y **rechazan duplicados** automáticamente (pura matemática). 
  * *Uso ideal:* Una colección de los IDs de los jugadores en la partida (es imposible que haya dos IDs iguales).
* **Diccionarios `{clave: valor}`:** Los datos no se guardan por posición (0, 1, 2...), sino que se guardan asociados a una etiqueta o "llave" que vos definís. 
  * *Uso ideal:* Las estadísticas completas de un personaje (`{"fuerza": 10, "agilidad": 5}`).sigamos al proximo

## 3. Zoom a los Diccionarios
A diferencia de las listas donde accedemos por un número de índice (`lista[0]`), en los diccionarios accedemos mediante una **clave** (`diccionario["nombre"]`). Son mutables y a partir de Python 3.7 también mantienen el orden en que agregaste los elementos.

### Operaciones principales:
* **Acceso directo vs Seguro:** * `diccionario["clave"]`: Si la clave no existe, el programa "explota" (tira error `KeyError`).
  * `diccionario.get("clave")`: Si la clave no existe, no explota, simplemente devuelve `None` (o un valor por defecto que le configures). Es la forma profesional de buscar datos.
* **`keys()`:** Te devuelve una lista solo con las "llaves" o etiquetas.
* **`values()`:** Te devuelve una lista solo con los valores guardados.
* **`items()`:** Te devuelve todo junto (pares de clave y valor). Es ideal para usar en ciclos `for`.
* **Eliminar:** Se usa `pop("clave")` para borrar un elemento y que te devuelva su valor al mismo tiempo, o la palabra reservada `del diccionario["clave"]`.