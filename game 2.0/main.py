from vpython import *
import random
import pygame

#Variables
coins = 0
deltaTime = 0.1
def detectar_Colision(player, moneda):
    global coins
    distancia = mag(player.cubo.pos - moneda.coin.pos)
    if distancia < (player.cubo.size.x/2 + moneda.coin.radius):  # asumiendo cubo y radio
        sonido.play()
        moneda.coin.pos.y = 100
        moneda.coin.visible = False
        coins += 1
        canvas.caption = f"<h1>Puntos: {coins}</h1>"
        print(coins)
        return True
    else:
        player.cubo.color = color.orange
        return False
class Cubo():
	def __init__(self, pos, size, color):
		self.pos = pos
		self.size = size
		self.color = color
		self.velocidad = vector(15,15,15)
		self.cubo = box(pos=pos, size=size, color=color)

	def movimiento(self):
		global deltaTime
		if 'right' in keysdown():
			self.cubo.pos.x += self.velocidad.x * deltaTime 
		elif 'left' in keysdown():
			self.cubo.pos.x -= self.velocidad.x	* deltaTime
		elif 'down' in keysdown():
			self.cubo.pos.z += self.velocidad.z * deltaTime
		elif 'up' in keysdown():
			self.cubo.pos.z -= self.velocidad.z * deltaTime
		elif ' ' in keysdown():
			self.cubo.pos.y += self.velocidad.y * deltaTime
class Coin():
	def __init__(self):
		self.coin = cylinder(pos=vector(random.randint(-500, 500), 0.5, random.randint(-500, 500)), radius=1, color=color.yellow)

	def rotate(self):
		self.coin.rotate(angle=pi/(random.randint(15,25)), axis=vector(0,1,0))
			
#Creo el person y el canvas
canvas = canvas(width=1000, height=400, background=color.blue, align="center", title="<h1>Player collecting Money</h1>", caption=f"<b>Coins: {coins}</b>")
player = Cubo(vector(random.randint(-10, 10),0,random.randint(-10, 10)), vector(2,2,2), color.red)
piso = Cubo(vector(0,-0.5,0), vector(-1000,0,1000), color.green)
#Posiciono la camara arriba y detras de la camara
canvas.camera.pos = player.pos - vector(0, -5, -10)
canvas.camera.axis = player.pos - canvas.camera.pos
#Cargamos el sonido de la moneda
pygame.init()
pygame.mixer.init()
sonido = pygame.mixer.Sound("coin.mp3")
lista_monedas = []
for i in range(0,1000):
	lista_monedas.append(Coin())

if __name__ == '__main__':
	while True:
		rate(60)
		canvas.camera.follow(player.cubo)
		player.movimiento()
		for i in range(0,1000):
			lista_monedas[i].rotate()
			detectar_Colision(player, lista_monedas[i])#COMPROBACION SI EL JUGADOR COLISIONÓ CON UNA lista_monedas