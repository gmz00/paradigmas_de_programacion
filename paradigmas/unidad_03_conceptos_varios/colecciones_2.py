# Un diccionario "anidado" (complejo)
personaje = {
    "nombre": "Lautaro",
    "clase": "Ingeniero",
    "nivel": 5,
    "armas": ["Teclado Mecánico", "Mouse Laser"] # Una lista adentro de un diccionario
}

print("--- 1. ACCESO SEGURO ---")
# Si busco "magia" directamente explota. Usamos get():
magia = personaje.get("magia", "No tiene magia")
print(f"Buscando magia: {magia}")

print("\n--- 2. AGREGAR Y ACTUALIZAR ---")
personaje["nivel"] = 6 # Actualiza porque "nivel" ya existe
personaje["gremio"] = "UTN" # Crea el dato porque "gremio" no existía
print(f"Nivel actualizado: {personaje['nivel']}, Gremio: {personaje['gremio']}")


print("\n--- 3. RECORRER UN DICCIONARIO ---")
# Usamos items() para separar la llave del valor en el ciclo for
for clave, valor in personaje.items():
    print(f"La clave '{clave}' contiene -> {valor}")

print("\n--- 4. ELIMINAR DATOS ---")
clase_borrada = personaje.pop("clase")
print(f"Le borramos la clase '{clase_borrada}'. El diccionario quedó así:")
print(personaje.keys()) # Vemos solo las llaves que quedaron