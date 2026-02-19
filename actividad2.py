import matplotlib.pyplot as plt 


calificaciones = ["2", "3", "4", "5", "3", "4", "4", "5", "2", "3", "4", "4", "5", "4", "3", "1"]


plt.hist(calificaciones, bins=16)
plt.title("distribuciones de calificaciones")
plt.xlabel("nota")
plt.ylabel("frecuencia")
plt.show()


