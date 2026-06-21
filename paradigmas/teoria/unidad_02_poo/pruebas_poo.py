class Personaje:
    def __init__(self, nombre, vida):
        self.nombre = nombre
        self.vida = vida

    def recibir_danio(self, cantidad):
        if self.vida > 0:
            self.vida -= cantidad
            print(f"{self.nombre} recibió {cantidad} de daño. Vida: {self.vida}")
        else:
            print(f"{self.nombre} ya no tiene HP.")

    def atacar(self, enemigo):
        pass # La clase padre no hace nada, obliga a las hijas a definirlo

# --- HERENCIA Y POLIMORFISMO ---

class Guerrero(Personaje):
    def __init__(self, nombre, vida, fuerza):
        super().__init__(nombre, vida) # Llama al __init__ del padre
        self.fuerza = fuerza

    def atacar(self, enemigo): # Polimorfismo (Sobrescritura)
        print(f"🗡️ {self.nombre} ataca con su espada a {enemigo.nombre}!")
        enemigo.recibir_danio(self.fuerza * 5)

class Mago(Personaje):
    def __init__(self, nombre, vida, poder_magico):
        super().__init__(nombre, vida)
        self.poder_magico = poder_magico

    def atacar(self, enemigo): # Polimorfismo (Sobrescritura)
        print(f"🔥 {self.nombre} lanza una bola de fuego a {enemigo.nombre}!")
        enemigo.recibir_danio(self.poder_magico * 3)

# --- ZONA DE PRUEBAS ---
guerrero = Guerrero("Arturo", 150, 10)
mago = Mago("Merlín", 80, 25)
orco = Personaje("Orco Feo", 300)

guerrero.atacar(orco)
mago.atacar(orco)
