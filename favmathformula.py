''''Name: favmathformula.py
Author: Marvin Perez
Purpose: Plot the Gaussian function and save it as an image file.
Date: 04/29/2026'''
import math
import matplotlib.pyplot as plt
import numpy as np

x = [i for i in np.arange(-10, 11, 0.1)]
y = [np.exp(-(i**2)) for i in x]


plt.linewidth = 5
plt.style.use('seaborn-v0_8-darkgrid')
plt.plot(x, y)
plt.title('Gaussian Function')
plt.xlabel('x')
plt.ylabel(r'$e^{-x^2}$')
plt.savefig('gaussian_function.png')
plt.show()
print(x)