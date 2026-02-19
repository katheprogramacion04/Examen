import matplotlib.pyplot as plt 

dias = ['Lunes', 'Martes', 'miercoles', 'jueves', 'viernes']
temperatura = ["20°", "17°", "25°", "12°", "15°"]


plt.plot(dias, temperatura)
plt.title("temperatura de la semana")
plt.xlabel("dias")
plt.ylabel("temperatura")
plt.show()


