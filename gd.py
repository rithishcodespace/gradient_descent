import numpy as np
import matplotlib.pyplot as plt

plt.ion()  # Turn on interactive mode

# Define function and derivative
def y_function(x):
    return x**2

def y_derivative(x):
    return 2*x

# Starting position
current_pos = (50, y_function(50))
learning_rate = 0.01

# Prepare X and Y for the curve
x = np.arange(-100, 100, 0.1)
y = y_function(x)

# Gradient descent animation
for _ in range(100):
    new_x = current_pos[0] - learning_rate * y_derivative(current_pos[0])
    new_y = y_function(new_x)
    current_pos = (new_x, new_y)

    plt.plot(x, y, label='y_function(x)')
    plt.scatter(current_pos[0], current_pos[1], color='red', s=100, label='Current position')
    plt.xlabel('x')
    plt.ylabel('y')
    plt.title('Gradient Descent Animation')
    plt.legend()
    plt.grid(True)
    plt.pause(0.01)   # small delay to see motion
    plt.clf()         # clear figure for next frame
