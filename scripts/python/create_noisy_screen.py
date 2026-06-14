import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
import random

# Initialize figure
fig, ax = plt.subplots()
fig.set_tight_layout(True)

# Create initial random noise
def generate_static(noise_level=0.5):
    """Generate random static noise"""
    return np.random.rand(100, 200) * noise_level

# Generate initial data
data = generate_static()

# Create the image object
im = ax.imshow(data, cmap="gray", interpolation="nearest")
ax.axis("off")

# Update function for animation
def update(frame):
    # Add dynamic noise with random intensities
    if frame % 10 == 0:
        # Simulate glitch lines or flickering effects
        glitch_data = generate_static(noise_level=random.uniform(0.5, 1.0))
        for _ in range(random.randint(1, 5)):  # Add glitch lines
            line_idx = random.randint(0, data.shape[0] - 1)
            glitch_data[line_idx, :] = np.random.rand(data.shape[1])
        im.set_data(glitch_data)
    else:
        # Refresh with subtle noise
        im.set_data(generate_static(noise_level=0.5))

# Create the animation
ani = FuncAnimation(fig, update, frames=25, interval=50, blit=False)

# Save the animation as a GIF
output_gif = "assets/generated/dysfunctional_screen.gif"
writer = PillowWriter(fps=20)  # Set frames per second
ani.save(output_gif, writer=writer)

print(f"Animation saved as {output_gif}")
plt.close(fig)
