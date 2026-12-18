from PIL import Image
import numpy as np

field = np.zeros((501, 501))

B0 = 1000000

field_eq = lambda d: B0/(d**2)


d = lambda x, y: np.sqrt((x*2 - center[0]*2)**2 + (y - center[1])**2)

center = (250, 250)

for x in range(501):
    for y in range(501):
        field[x, y] = 2*field_eq(d(x, y))
field[center[0] - 30 - 5: center[0] + 30 - 5, center[1] - 30 + 15: center[1] + 30 + 15] = 0
img = Image.fromarray(field)
img.show()
img.save("magneticField.png")