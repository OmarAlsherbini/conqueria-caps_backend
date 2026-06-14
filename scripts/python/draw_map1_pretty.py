import numpy as np
from scipy.interpolate import CubicSpline
from PIL import Image, ImageDraw
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

# Step 1: Define colors for each territory
defender_color = (0, 0, 255)   # Blue
attacker_color = (255, 0, 0)   # Red
neutral_color = (128, 128, 128)  # Gray

# Variable to control polygon fill
fill_polygons = True

# Step 2: Define the territory polygons with specified colors and transparencies
territories = [
    {"points": [(0, 0), (2000, 0), (2000, 545), (995, 1095), (0, 1095)], "color": defender_color},
    {"points": [(0, 1105), (1005, 1105), (1995, 1655), (1995, 2200), (0, 2200)], "color": defender_color},
    {"points": [(3005, 1105), (4000, 1105), (4000, 2200), (2005, 2200), (2005, 1655)], "color": neutral_color},
    {"points": [(2005, 0), (4000, 0), (4000, 1095), (3005, 1095), (2005, 545)], "color": defender_color},
    {"points": [(1005, 1100), (2000, 1645), (2995, 1100), (2000, 555)], "color": attacker_color}
]


# Load the images
green_landscape = Image.open('assets/img/map1_green.png')
asphalt_road_tile = Image.open('assets/img/asphalt_road_piece_433_595.png')

# Step 1: Slice a 50 px segment from the asphalt road tile horizontally
asphalt_road_slice = asphalt_road_tile.crop((0, 0, 100, asphalt_road_tile.height))
asphalt_road_slice.save('assets/img/road_slice.png')

# Step 2: Resize this slice to a width of 100 px, preserving aspect ratio for height
new_height = 70
aspect_ratio = asphalt_road_slice.width / asphalt_road_slice.height
new_width = int(new_height * aspect_ratio)
asphalt_road_piece = asphalt_road_slice.resize((new_width, new_height), resample=Image.Resampling.BICUBIC)
# Pre-mirror the asphalt road piece
asphalt_road_piece_mirrored = asphalt_road_piece.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
asphalt_road_piece.save('assets/img/asphalt_road_piece.png')
asphalt_road_piece_mirrored.save('assets/img/asphalt_road_piece_mirrored.png')

# Define spline curves data as per the given specifications
cities = [(500, 275), (500, 1925), (3500, 1925), (3500, 275), (2000, 1100)]
outposts = [(500, 1100), (3500, 1100), (2000, 275), (2000, 1925), (1500, 825), (2500, 825), (2500, 1375), (1500, 1375)]

# All curve data points as given
curve_data = [
    np.array([[500, 1100], [300, 893.75], [700, 687.5], [300, 481.25], [500, 275]]),
    np.array([[500, 1100], [300, 1306.25], [700, 1512.5], [300, 1718.75], [500, 1925]]),
    np.array([[3500, 1100], [3700, 893.75], [3300, 687.5], [3700, 481.25], [3500, 275]]),
    np.array([[3500, 1100], [3700, 1306.25], [3300, 1512.5], [3700, 1718.75], [3500, 1925]]),
    np.array([[2000, 275], [1625, 150], [1250, 400], [875, 150], [500, 275]]),
    np.array([[2000, 275], [2375, 150], [2750, 400], [3125, 150], [3500, 275]]),
    np.array([[2000, 1925], [1625, 2050], [1250, 1800], [875, 2050], [500, 1925]]),
    np.array([[2000, 1925], [2375, 2050], [2750, 1800], [3125, 2050], [3500, 1925]]),
    np.array([[1500, 825], [500, 275]]),
    np.array([[1500, 825], [2000, 1100]]),
    np.array([[2500, 825], [500, 1925]]),
    np.array([[2500, 825], [2000, 1100]]),
    np.array([[2500, 1375], [3500, 1925]]),
    np.array([[2500, 1375], [2000, 1100]]),
    np.array([[1500, 1375], [3500, 275]]),
    np.array([[1500, 1375], [2000, 1100]])
]

# Function to calculate arc length of a spline
def spline_length(points, num_points=1000):
    t = np.linspace(0, 1, len(points))
    x, y = points[:, 0], points[:, 1]
    spline_x = CubicSpline(t, x)
    spline_y = CubicSpline(t, y)
    t_smooth = np.linspace(0, 1, num_points)
    x_smooth = spline_x(t_smooth)
    y_smooth = spline_y(t_smooth)
    dx = np.diff(x_smooth)
    dy = np.diff(y_smooth)
    return np.sum(np.sqrt(dx**2 + dy**2))


# Function to calculate arc length of a spline
def spline_length(points, num_points=1000):
    t = np.linspace(0, 1, len(points))
    x, y = points[:, 0], points[:, 1]
    spline_x = CubicSpline(t, x)
    spline_y = CubicSpline(t, y)
    t_smooth = np.linspace(0, 1, num_points)
    x_smooth = spline_x(t_smooth)
    y_smooth = spline_y(t_smooth)
    dx = np.diff(x_smooth)
    dy = np.diff(y_smooth)
    return np.sum(np.sqrt(dx**2 + dy**2))

# Function to calculate arc length of a spline
def spline_length(points, num_points=1000):
    t = np.linspace(0, 1, len(points))
    x, y = points[:, 0], points[:, 1]
    spline_x = CubicSpline(t, x)
    spline_y = CubicSpline(t, y)
    t_smooth = np.linspace(0, 1, num_points)
    x_smooth = spline_x(t_smooth)
    y_smooth = spline_y(t_smooth)
    dx = np.diff(x_smooth)
    dy = np.diff(y_smooth)
    return np.sum(np.sqrt(dx**2 + dy**2))

# Function to place road tiles along each spline curve path at specified intervals
def place_road_on_spline(green_landscape, asphalt_piece, asphalt_piece_mirrored, points, interval=50):
    """
    Places road along a spline at specified intervals, alternating between original and mirrored pieces.
    """
    # Calculate spline interpolation with high resolution for smoothness
    t = np.linspace(0, 1, len(points))
    x, y = points[:, 0], points[:, 1]
    spline_x = CubicSpline(t, x)
    spline_y = CubicSpline(t, y)
    t_smooth = np.linspace(0, 1, 1000)
    x_smooth = spline_x(t_smooth)
    y_smooth = spline_y(t_smooth)

    # Calculate total length of the spline and number of segments
    total_length = spline_length(points)
    num_segments = int(total_length // interval)
    
    # Place road segments along the spline
    current_length = 0
    for i in range(num_segments):
        road_piece = asphalt_piece if i % 2 == 0 else asphalt_piece_mirrored

        # Locate position along the spline
        point_idx = int((current_length / total_length) * (len(x_smooth) - 1))
        x_pos = x_smooth[point_idx]
        y_pos = y_smooth[point_idx]
        
        # Calculate direction angle and reverse it
        if point_idx < len(x_smooth) - 1:
            dx = x_smooth[point_idx + 1] - x_smooth[point_idx]
            dy = y_smooth[point_idx + 1] - y_smooth[point_idx]
        else:
            dx = x_smooth[point_idx] - x_smooth[point_idx - 1]
            dy = y_smooth[point_idx] - y_smooth[point_idx - 1]
        
        angle = -np.degrees(np.arctan2(dy, dx))  # Reverse rotation direction

        # Rotate road piece based on the corrected angle
        rotated_piece = road_piece.rotate(angle, resample=Image.Resampling.BICUBIC, expand=True)

        # Calculate position and paste on the green landscape at the current point
        pos_x = int(x_pos - rotated_piece.width / 2)
        pos_y = int(y_pos - rotated_piece.height / 2)
        green_landscape.paste(rotated_piece, (pos_x, pos_y), rotated_piece)

        # Increment length along spline
        current_length += interval

# Apply path placement on each curve
for curve_points in curve_data:
    place_road_on_spline(green_landscape, asphalt_road_piece, asphalt_road_piece_mirrored, curve_points, interval=3)

# Function to draw polygons on an image
def draw_territory_polygons(image, territories, fill_polygons):
    draw = ImageDraw.Draw(image, "RGBA")
    for territory in territories:
        color = territory["color"]
        points = territory["points"]
        
        # Outline color with no transparency
        outline_color = color + (255,)

        # Check fill condition
        if fill_polygons:
            if color != neutral_color:
                # Very high transparency (e.g., 88%)
                fill_color = color + (int(255 * 0.12),)
            else:
                fill_color = (0, 0, 0, 0)  # Transparent fill for neutral color
        else:
            fill_color = (0, 0, 0, 0)  # No fill if fill_polygons is False

        # Draw polygon with specified outline and fill
        draw.polygon(points, fill=fill_color, outline=outline_color, width=5)

# Draw the polygons on the green landscape
draw_territory_polygons(green_landscape, territories, fill_polygons)

# Save the final image
green_landscape.save('assets/img/map1.png')
