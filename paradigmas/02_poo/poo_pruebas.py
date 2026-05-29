class Personaje:
    # 1. El constructor: Define cómo nace el personaje
    def __init__(self, nombre, vida, mana):
        self.nombre = nombre
        self.vida = vida
        self.mana = mana
        self.inventario = [] # Nace con el inventario vacío
        print(f"Ha nacido {self.nombre} con {self.vida} HP.")

    # 2. Un método simple
    def agarrar_objeto(self, objeto):
        self.inventario.append(objeto)
        print(f"{self.nombre} agarró: {objeto}")

    def recibir_danio(self, cantidad):
        if self.vida > 0:
            self.vida -=  cantidad
            if self.vida <= 0:
                self.vida = 0
                print(f"{self.nombre}, murió")
                
            print(f"{self.nombre} recibio {cantidad} de daño, su vida actual es {self.vida}") 
        else:
            print(f"{self.nombre} no tiene hp")


# --- ZONA DE PRUEBAS (Fuera de la clase) ---

# Instanciamos dos objetos distintos a partir del mismo molde
jugador1 = Personaje("Lautaro", 100, 50)
enemigo = Personaje("Orco", 300, 10)

enemigo2 = Personaje("Ogro", 0, 10)
enemigo3 = Personaje("Rada", 60, 10)
enemigo4 = Personaje("Rata", 60, 10)

# Usamos sus métodos
jugador1.agarrar_objeto("Poción de vida")
enemigo.agarrar_objeto("Hacha oxidada")

jugador1.recibir_danio(36)
enemigo2.recibir_danio(36)
enemigo3.recibir_danio(60)
enemigo4.recibir_danio(70)