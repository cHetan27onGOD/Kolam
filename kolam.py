"""
Kolam Generator Module

This module provides functionality to generate Kolam patterns as SVG markup.
Kolam is a traditional Indian art form of geometric patterns.
"""
import math
import os

def generate_kolam(grid_size=7, pattern='basic') -> str:
    """
    Generate a Kolam pattern as SVG markup.
    
    Args:
        grid_size (int): Size of the grid (must be odd). Default is 7.
        pattern (str): Type of pattern to generate. Options: 'dots-only', 'basic', 'advanced'.
                      Default is 'basic'.
    
    Returns:
        str: SVG markup as a string.
    """
    # Ensure grid size is odd
    if grid_size % 2 == 0:
        grid_size += 1
    
    # SVG parameters
    dot_radius = 3
    cell_size = 30
    padding = 20
    svg_width = grid_size * cell_size + 2 * padding
    svg_height = grid_size * cell_size + 2 * padding
    
    # Start SVG
    svg = f'<svg width="{svg_width}" height="{svg_height}" xmlns="http://www.w3.org/2000/svg">\n'
    svg += f'  <rect width="100%" height="100%" fill="#f9f9f9"/>\n'
    
    # Generate grid dots
    dots = _generate_grid_dots(grid_size, cell_size, padding, dot_radius)
    svg += dots
    
    # Generate pattern based on selection
    if pattern == 'dots-only':
        # Only dots, no lines
        pass
    elif pattern == 'basic':
        svg += _generate_basic_pattern(grid_size, cell_size, padding)
    elif pattern == 'advanced':
        svg += _generate_advanced_pattern(grid_size, cell_size, padding)
    else:
        # Default to basic if pattern is not recognized
        svg += _generate_basic_pattern(grid_size, cell_size, padding)
    
    # End SVG
    svg += '</svg>'
    return svg

def _generate_grid_dots(grid_size, cell_size, padding, dot_radius):
    """Generate SVG for grid dots."""
    svg = '  <!-- Grid Dots -->\n'
    for i in range(grid_size):
        for j in range(grid_size):
            x = j * cell_size + padding
            y = i * cell_size + padding
            svg += f'  <circle cx="{x}" cy="{y}" r="{dot_radius}" fill="#333"/>\n'
    return svg

def _generate_basic_pattern(grid_size, cell_size, padding):
    """Generate a basic Kolam pattern."""
    svg = '  <!-- Basic Pattern -->\n'
    svg += '  <path d="'
    
    # Create a simple pattern connecting dots in a zigzag pattern
    center = grid_size // 2
    
    # Start from center
    start_x = center * cell_size + padding
    start_y = center * cell_size + padding
    svg += f'M {start_x} {start_y} '
    
    # Create a spiral pattern
    for i in range(1, center + 1):
        # Move right
        svg += f'L {(center + i) * cell_size + padding} {center * cell_size + padding} '
        # Move down
        svg += f'L {(center + i) * cell_size + padding} {(center + i) * cell_size + padding} '
        # Move left
        svg += f'L {(center - i) * cell_size + padding} {(center + i) * cell_size + padding} '
        # Move up
        svg += f'L {(center - i) * cell_size + padding} {(center - i) * cell_size + padding} '
        # Move right to close the loop
        svg += f'L {(center + i + 1) * cell_size + padding} {(center - i) * cell_size + padding} '
    
    svg += '" fill="none" stroke="#e91e63" stroke-width="2" />\n'
    return svg

def _generate_advanced_pattern(grid_size, cell_size, padding):
    """Generate an advanced Kolam pattern with more complex geometry."""
    svg = '  <!-- Advanced Pattern -->\n'
    
    # Use a flower-like pattern
    center_x = (grid_size // 2) * cell_size + padding
    center_y = (grid_size // 2) * cell_size + padding
    radius = (grid_size // 2) * cell_size * 0.8
    
    # Create flower petals
    svg += '  <path d="'
    num_petals = 8
    for i in range(num_petals):
        angle = 2 * math.pi * i / num_petals
        next_angle = 2 * math.pi * (i + 1) / num_petals
        
        # Outer point
        outer_x = center_x + radius * math.cos(angle)
        outer_y = center_y + radius * math.sin(angle)
        
        # Control points for curve
        ctrl1_x = center_x + radius * 0.8 * math.cos(angle + math.pi/8)
        ctrl1_y = center_y + radius * 0.8 * math.sin(angle + math.pi/8)
        
        ctrl2_x = center_x + radius * 0.8 * math.cos(next_angle - math.pi/8)
        ctrl2_y = center_y + radius * 0.8 * math.sin(next_angle - math.pi/8)
        
        # Next outer point
        next_outer_x = center_x + radius * math.cos(next_angle)
        next_outer_y = center_y + radius * math.sin(next_angle)
        
        if i == 0:
            svg += f'M {outer_x} {outer_y} '
        
        # Create a curved petal
        svg += f'C {ctrl1_x} {ctrl1_y}, {ctrl2_x} {ctrl2_y}, {next_outer_x} {next_outer_y} '
    
    svg += 'Z" fill="none" stroke="#3f51b5" stroke-width="2" />\n'
    
    # Add inner circles
    svg += f'  <circle cx="{center_x}" cy="{center_y}" r="{radius * 0.5}" fill="none" stroke="#009688" stroke-width="2" />\n'
    svg += f'  <circle cx="{center_x}" cy="{center_y}" r="{radius * 0.3}" fill="none" stroke="#ff9800" stroke-width="2" />\n'
    
    return svg

# Test code to run when the module is executed directly
if __name__ == "__main__":
    # Generate and save a basic pattern
    basic_svg = generate_kolam(grid_size=9, pattern='basic')
    with open('basic_kolam.svg', 'w') as f:
        f.write(basic_svg)
    print(f"Basic Kolam saved to {os.path.abspath('basic_kolam.svg')}")
    
    # Generate and save an advanced pattern
    advanced_svg = generate_kolam(grid_size=11, pattern='advanced')
    with open('advanced_kolam.svg', 'w') as f:
        f.write(advanced_svg)
    print(f"Advanced Kolam saved to {os.path.abspath('advanced_kolam.svg')}")
