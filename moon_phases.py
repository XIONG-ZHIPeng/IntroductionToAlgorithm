import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.patches import Circle, Wedge
import matplotlib.patches as patches

# Set font for better compatibility
plt.rcParams['font.sans-serif'] = ['DejaVu Sans', 'Arial']
plt.rcParams['axes.unicode_minus'] = False

# Create figure and axes
fig, ax = plt.subplots(figsize=(12, 10))
ax.set_xlim(-1.5, 1.5)
ax.set_ylim(-2.0, 2.0)
ax.set_aspect('equal')
ax.axis('off')
ax.set_facecolor('black')

# Moon phase information (English for compatibility)
moon_phases_info = [
    {"name": "New Moon 🌑", "stage": "New", "description": "Moon between Earth and Sun, invisible", "visibility": "0%"},
    {"name": "Waxing Crescent 🌒", "stage": "Waxing Early", "description": "Right side 1-25% visible", "visibility": "1-25%"},
    {"name": "First Quarter 🌓", "stage": "Waxing Mid", "description": "Right side 50% visible", "visibility": "50%"},
    {"name": "Waxing Gibbous 🌔", "stage": "Waxing Late", "description": "Right side 75-99% visible", "visibility": "75-99%"},
    {"name": "Full Moon 🌕", "stage": "Full", "description": "Earth between Moon and Sun, fully visible", "visibility": "100%"},
    {"name": "Waning Gibbous 🌖", "stage": "Waning Early", "description": "Left side 75-99% visible", "visibility": "75-99%"},
    {"name": "Last Quarter 🌗", "stage": "Waning Mid", "description": "Left side 50% visible", "visibility": "50%"},
    {"name": "Waning Crescent 🌘", "stage": "Waning Late", "description": "Left side 1-25% visible", "visibility": "1-25%"}
]

def create_moon_shape(phase_angle, radius=1.0):
    """
    Create moon shape
    phase_angle: moon phase angle, 0=new moon, π=full moon
    Returns coordinates for bright and dark areas
    """
    # Generate circle boundary points
    theta = np.linspace(0, 2*np.pi, 200)
    x_circle = radius * np.cos(theta)
    y_circle = radius * np.sin(theta)
    
    # Calculate illumination percentage
    illumination = (1 + np.cos(phase_angle)) / 2
    
    # Calculate ellipse boundary parameter
    ellipse_factor = np.cos(phase_angle)
    
    # Determine bright areas
    bright_x = []
    bright_y = []
    dark_x = []
    dark_y = []
    
    for i in range(len(x_circle)):
        x, y = x_circle[i], y_circle[i]
        boundary_x = ellipse_factor * np.sqrt(max(0, 1 - y**2))
        
        # Determine which side is bright based on phase_angle
        if phase_angle <= np.pi:  # Waxing phases
            if x >= boundary_x:  # Right side bright
                bright_x.append(x)
                bright_y.append(y)
            else:
                dark_x.append(x)
                dark_y.append(y)
        else:  # Waning phases
            if x <= boundary_x:  # Left side bright
                bright_x.append(x)
                bright_y.append(y)
            else:
                dark_x.append(x)
                dark_y.append(y)
    
    return np.array(bright_x), np.array(bright_y), np.array(dark_x), np.array(dark_y), illumination

def draw_moon_phase(ax, phase_angle, frame_num, total_frames):
    """Draw specified moon phase"""
    ax.clear()
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-2.0, 2.0)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_facecolor('black')
    
    # Get moon shape data
    bright_x, bright_y, dark_x, dark_y, illumination = create_moon_shape(phase_angle)
    
    # Draw moon base circle (dark side)
    dark_circle = Circle((0, 0), 1, color='#1a1a1a', ec='#666666', linewidth=2)
    ax.add_patch(dark_circle)
    
    # Draw bright side (golden color)
    if illumination > 0.01:
        theta = np.linspace(0, 2*np.pi, 200)
        x_full = np.cos(theta)
        y_full = np.sin(theta)
        
        ellipse_factor = np.cos(phase_angle)
        
        if phase_angle <= np.pi:  # Waxing phase - right side bright
            x_coords = []
            y_coords = []
            for x, y in zip(x_full, y_full):
                boundary_x = ellipse_factor * np.sqrt(max(0, 1 - y**2))
                if x >= boundary_x:
                    x_coords.append(x)
                    y_coords.append(y)
                else:
                    x_coords.append(boundary_x)
                    y_coords.append(y)
            
            if len(x_coords) > 2:
                bright_patch = patches.Polygon(list(zip(x_coords, y_coords)), 
                                             facecolor='#FFD700', ec='#FFA500', 
                                             linewidth=1, alpha=0.9)
                ax.add_patch(bright_patch)
                
                # Add highlight effect
                if illumination > 0.1:
                    highlight = patches.Polygon(list(zip(x_coords, y_coords)), 
                                              facecolor='#FFFF99', alpha=0.3)
                    ax.add_patch(highlight)
        
        else:  # Waning phase - left side bright
            x_coords = []
            y_coords = []
            for x, y in zip(x_full, y_full):
                boundary_x = ellipse_factor * np.sqrt(max(0, 1 - y**2))
                if x <= boundary_x:
                    x_coords.append(x)
                    y_coords.append(y)
                else:
                    x_coords.append(boundary_x)
                    y_coords.append(y)
            
            if len(x_coords) > 2:
                bright_patch = patches.Polygon(list(zip(x_coords, y_coords)), 
                                             facecolor='#FFD700', ec='#FFA500', 
                                             linewidth=1, alpha=0.9)
                ax.add_patch(bright_patch)
                
                # Add highlight effect
                if illumination > 0.1:
                    highlight = patches.Polygon(list(zip(x_coords, y_coords)), 
                                              facecolor='#FFFF99', alpha=0.3)
                    ax.add_patch(highlight)
    
    # Determine current moon phase stage
    phase_index = int((phase_angle / (2 * np.pi)) * 8) % 8
    current_phase = moon_phases_info[phase_index]
    
    # Calculate cycle progress
    cycle_progress = (frame_num / total_frames) * 100
    
    # Add moon phase name (large font, highlighted)
    ax.text(0, -1.3, current_phase["name"], 
            fontsize=24, ha='center', va='center', color='#FFD700', weight='bold')
    
    # Add phase stage (medium font)
    ax.text(0, -1.55, f'Phase: {current_phase["stage"]}', 
            fontsize=16, ha='center', va='center', color='#87CEEB', weight='bold')
    
    # Add illumination and phase angle info
    illumination_percent = illumination * 100
    ax.text(0, 1.4, f'Illumination: {illumination_percent:.1f}% | Angle: {np.degrees(phase_angle):.1f}°', 
            fontsize=14, ha='center', va='center', color='white', weight='bold')
    
    # Add visibility info
    ax.text(0, 1.6, f'Visibility: {current_phase["visibility"]}', 
            fontsize=12, ha='center', va='center', color='#90EE90')
    
    # Add detailed description
    ax.text(0, -1.8, current_phase["description"], 
            fontsize=12, ha='center', va='center', color='#CCCCCC', style='italic')
    
    # Add cycle progress
    ax.text(-1.4, 1.7, f'Lunar Cycle: {cycle_progress:.1f}%', 
            fontsize=10, ha='left', va='center', color='#FFA07A')
    
    # Add day information
    current_day = (frame_num / total_frames) * 29.53
    ax.text(1.4, 1.7, f'Day {current_day:.1f}', 
            fontsize=10, ha='right', va='center', color='#FFA07A')
    
    # Add direction indicator
    if phase_angle <= np.pi:
        direction = "Waxing →"
        direction_color = '#90EE90'
    else:
        direction = "← Waning"
        direction_color = '#FFB6C1'
    
    ax.text(0, 1.2, direction, 
            fontsize=14, ha='center', va='center', color=direction_color, weight='bold')

# Create animation data: complete lunar cycle
frames = 120
phase_angles = np.linspace(0, 2 * np.pi, frames)

def update(frame):
    """Animation update function"""
    draw_moon_phase(ax, phase_angles[frame], frame, frames)
    return []

# Create animation
ani = FuncAnimation(fig, update, frames=frames, interval=150, repeat=True, blit=False)

# Add title
fig.suptitle('Moon Phases Animation - Lunar Cycle (29.53 days)', 
             fontsize=22, color='white', y=0.95, weight='bold')

# Save animation with proper error handling
print("Saving moon phases animation...")
try:
    # Save as GIF using Pillow (which is available)
    ani.save('moon_phases.gif', writer='pillow', fps=8, dpi=100)
    print("Animation saved as moon_phases.gif")
    print("To view the animation, run:")
    print("$BROWSER moon_phases.gif")
    
except Exception as e:
    print(f"Error saving animation: {e}")
    print("Showing animation instead...")

# Display animation
plt.tight_layout()
plt.show()