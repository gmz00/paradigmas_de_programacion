# 1. Creamos la clase independiente "Arma"
class Arma:
    def __init__(self, nombre, danio):
        self.nombre = nombre
        self.danio = danio
        
    def usar(self):
        return self.danio

# 2. Creamos al Jugador
class Jugador:
    def __init__(self, nombre, arma_equipada):
        self.nombre = nombre
        self.arma = arma_equipada # ¡COMPOSICIÓN! Guardamos un objeto dentro de otro

    def atacar(self):
        # El jugador delega el cálculo del daño al objeto arma
        danio_causado = self.arma.usar()
        print(f"{self.nombre} disparó su {self.arma.nombre} y causó {danio_causado} de daño.")

# --- ZONA DE PRUEBAS ---
# Instanciamos primero las armas
ak47 = Arma("AK-47", 36)
glock = Arma("Glock-18", 12)

# Instanciamos al jugador y le "inyectamos" el arma elegida
lautaro = Jugador("Lautaro", ak47)
lautaro.atacar()

# Cambiamos de arma al vuelo (la magia de la composición)
lautaro.arma = glock
lautaro.atacar()