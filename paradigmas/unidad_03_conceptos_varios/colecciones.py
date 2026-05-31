print("--- 1. LISTAS (Mutables) ---")
inventario = ["Espada", "Poción", "Escudo"]
inventario.append("Arco") # Agregamos algo nuevo
inventario[0] = "Espada Rota" # Modificamos un elemento
print(f"Lista final: {inventario}")

print("\n--- 2. TUPLAS (Inmutables) ---")
coordenadas_respawn = (150, 300)
# coordenadas_respawn[0] = 200  <-- Si descomentás esto, el programa explota porque no se puede cambiar.
print(f"Tupla: {coordenadas_respawn}")

print("\n--- 3. CONJUNTOS / SETS (Sin duplicados) ---")
jugadores_activos = {"Lautaro", "Pepe", "Lautaro", "Maria"}
# Vas a ver que "Lautaro" se imprime una sola vez porque el Set borra el duplicado solo.
print(f"Set: {jugadores_activos}")

print("\n--- 4. DICCIONARIOS (Clave: Valor) ---")
estadisticas = {
    "hp": 100,
    "mana": 50,
    "clase": "Guerrero"
}
estadisticas["hp"] = 80 # Modificamos el valor buscando por su "llave"
print(f"Diccionario: Vida actual -> {estadisticas['hp']}")

diccionario_mio = {"vida": 200,
                "mana": 20,
                "ataque":10
                }

print(diccionario_mio["mana"])
