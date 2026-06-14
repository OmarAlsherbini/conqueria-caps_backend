import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter

# Initialize figure
fig, ax = plt.subplots()
fig.set_tight_layout(True)

# Screen dimensions
height, width = 480, 720  # Adjust dimensions for desired aspect ratio

# Function to create a dark green background with a grid
def create_tech_screen():
    """Generate a dark green digital screen with subtle grid."""
    base_screen = np.zeros((height, width, 3))  # RGB screen (3 channels)
    base_screen[:, :, 1] = 0.1  # Dark green base

    # Add grid lines
    grid_spacing = 20
    for i in range(0, height, grid_spacing):
        base_screen[i:i+1, :, 1] = 0.15  # Horizontal grid lines (slightly lighter green)
    for j in range(0, width, grid_spacing):
        base_screen[:, j:j+1, 1] = 0.15  # Vertical grid lines

    return base_screen

# Generate initial screen
screen = create_tech_screen()

# Create the image object
im = ax.imshow(screen, interpolation="nearest")
ax.axis("off")

# Speeds and frames calculation
vertical_speed = 2  # Slower line speed (pixels per frame)
total_frames = int(width / vertical_speed)  # Total frames for the vertical line to finish

# Horizontal line calculations
horizontal_sweeps = 3  # Number of times the horizontal line should sweep
horizontal_speed = height / (total_frames / horizontal_sweeps)  # Adjust speed for integer sweeps
horizontal_frames_per_sweep = int(height / horizontal_speed)  # Frames per horizontal sweep

# Initial positions
horizontal_position = 0
vertical_position = width - 1  # Start from the right edge

# Scanning lines
horizontal_line = np.zeros_like(screen)
vertical_line = np.zeros_like(screen)
line_thickness = 2

# Update function for animation
def update(frame):
    global horizontal_position, vertical_position

    # Clear the scanning lines
    horizontal_line[:, :, :] = 0
    vertical_line[:, :, :] = 0

    # Update the position of the horizontal scanning line
    horizontal_line[int(horizontal_position):int(horizontal_position)+line_thickness, :, 1] = 0.2  # Brighter green
    horizontal_position += horizontal_speed
    if horizontal_position >= height:  # Reset after crossing the bottom
        horizontal_position = 0

    # Update the position of the vertical scanning line
    vertical_line[:, int(vertical_position):int(vertical_position)+line_thickness, 1] = 0.2  # Brighter green
    vertical_position -= vertical_speed
    if vertical_position <= 0:  # Reset after crossing the left
        vertical_position = width - 1

    # Combine the base screen and the scanning lines
    updated_screen = screen + horizontal_line + vertical_line
    im.set_data(updated_screen)

# Create the animation
ani = FuncAnimation(fig, update, frames=total_frames, interval=50, blit=False)

# Save the animation as a GIF
output_gif = "assets/generated/tech_screen_animation_with_scanning_lines.gif"
writer = PillowWriter(fps=20)
ani.save(output_gif, writer=writer)

print(f"Animation saved as {output_gif}. Number of frames: {total_frames}")
plt.close(fig)
