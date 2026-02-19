import matplotlib.pyplot as plt 


cursos= ["matematicas", "español", "ingles", "matematicas", "etica", "etica", "relogion", "español", "español", "ingles", "religion", "matematicas", "etica", "español", "ingles", "matematicas"]


plt.hist(cursos, bins=16)
plt.title("distribuciones de ")
plt.xlabel("cursos")
plt.ylabel("asistencia")
plt.show()

