import PIL
import numpy as np

img = np.zeros((500, 500))

t = 0.001 # meters
e = 1.602176634*10**-19 # coloumbs
n = 6.21*10**20 # Electrons

velocity = lambda I, B: (I*B)/(t*e*n)



print(img)