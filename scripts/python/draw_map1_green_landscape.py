from PIL import Image

# Load the green tile
green_tile_path = 'assets/img/green5_320.png'  # Assuming this is the correct path for the green tile
green_tile = Image.open(green_tile_path)

# Define the dimensions for the final map
map_width, map_height = 4000, 2200

# Calculate the number of tiles needed across width and height
tile_width, tile_height = green_tile.size
tiles_x = (map_width // tile_width) + 1
tiles_y = (map_height // tile_height) + 1

# Create a new image to hold the final tiled green landscape
green_landscape = Image.new('RGB', (map_width, map_height))

# Tile the green tile across the landscape
for x in range(tiles_x):
    for y in range(tiles_y):
        # Calculate the position for the tile
        pos_x = x * tile_width
        pos_y = y * tile_height
        # Paste the tile at the calculated position
        green_landscape.paste(green_tile, (pos_x, pos_y))

# Save the resulting green landscape
green_landscape_output_path = 'assets/img/map1_green.png'
green_landscape.save(green_landscape_output_path)
green_landscape_output_path
