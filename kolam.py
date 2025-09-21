def _generate_floral_pattern(grid_size, cell_size, padding):
    """Generate a floral Kolam pattern."""
    svg = '  <!-- Floral Pattern -->\n'
    
    center_x = (grid_size // 2) * cell_size + padding
    center_y = (grid_size // 2) * cell_size + padding
    radius = (grid_size // 2) * cell_size * 0.8
    
    # Create flower petals
    svg += '  <path d="'
    num_petals = 6
    for i in range(num_petals):
        angle = 2 * math.pi * i / num_petals
        next_angle = 2 * math.pi * (i + 1) / num_petals
        
        # Petal points
        outer_x = center_x + radius * math.cos(angle)
        outer_y = center_y + radius * math.sin(angle)
        
        # Control points for curve
        ctrl1_x = center_x + radius * 1.2 * math.cos(angle + math.pi/12)
        ctrl1_y = center_y + radius * 1.2 * math.sin(angle + math.pi/12)
        
        ctrl2_x = center_x + radius * 1.2 * math.cos(next_angle - math.pi/12)
        ctrl2_y = center_y + radius * 1.2 * math.sin(next_angle - math.pi/12)
        
        # Next outer point
        next_outer_x = center_x + radius * math.cos(next_angle)
        next_outer_y = center_y + radius * math.sin(next_angle)
        
        if i == 0:
            svg += f'M {outer_x} {outer_y} '
        
        # Create a curved petal
        svg += f'C {ctrl1_x} {ctrl1_y}, {ctrl2_x} {ctrl2_y}, {next_outer_x} {next_outer_y} '
    
    svg += 'Z" fill="none" stroke="#ff5722" stroke-width="2" />\n'
    
    # Add decorative elements
    for i in range(num_petals):
        angle = 2 * math.pi * i / num_petals
        inner_x = center_x + radius * 0.5 * math.cos(angle)
        inner_y = center_y + radius * 0.5 * math.sin(angle)
        svg += f'  <circle cx="{inner_x}" cy="{inner_y}" r="5" fill="none" stroke="#4caf50" stroke-width="1.5" />\n'
    
    # Center decoration
    svg += f'  <circle cx="{center_x}" cy="{center_y}" r="{radius * 0.3}" fill="none" stroke="#ff9800" stroke-width="2" />\n'
    svg += f'  <circle cx="{center_x}" cy="{center_y}" r="{radius * 0.15}" fill="none" stroke="#ff9800" stroke-width="1" />\n'
    
    return svg

def _generate_geometric_pattern(grid_size, cell_size, padding):
    """Generate a geometric Kolam pattern."""
    svg = '  <!-- Geometric Pattern -->\n'
    
    center_x = (grid_size // 2) * cell_size + padding
    center_y = (grid_size // 2) * cell_size + padding
    radius = (grid_size // 2) * cell_size * 0.8
    
    # Create concentric shapes
    shapes = ['square', 'diamond', 'octagon']
    colors = ['#673ab7', '#2196f3', '#009688']
    
    for i, shape in enumerate(shapes):
        scale = 0.9 - (i * 0.25)
        if scale <= 0:
            continue
            
        shape_radius = radius * scale
        
        if shape == 'square':
            # Draw square
            half_side = shape_radius * 0.8
            svg += f'  <rect x="{center_x - half_side}" y="{center_y - half_side}" width="{half_side * 2}" height="{half_side * 2}" fill="none" stroke="{colors[i]}" stroke-width="2" />\n'
        
        elif shape == 'diamond':
            # Draw diamond (rotated square)
            svg += '  <polygon points="'
            for j in range(4):
                angle = math.pi/4 + (j * math.pi/2)
                x = center_x + shape_radius * math.cos(angle)
                y = center_y + shape_radius * math.sin(angle)
                svg += f"{x},{y} "
            svg += f'" fill="none" stroke="{colors[i]}" stroke-width="2" />\n'
        
        elif shape == 'octagon':
            # Draw octagon
            svg += '  <polygon points="'
            for j in range(8):
                angle = j * math.pi/4
                x = center_x + shape_radius * math.cos(angle)
                y = center_y + shape_radius * math.sin(angle)
                svg += f"{x},{y} "
            svg += f'" fill="none" stroke="{colors[i]}" stroke-width="2" />\n'
    
    # Add connecting lines
    svg += '  <path d="'
    num_points = 8
    for i in range(num_points):
        angle = 2 * math.pi * i / num_points
        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)
        
        if i == 0:
            svg += f'M {x} {y} '
        else:
            svg += f'L {x} {y} '
    
    svg += 'Z" fill="none" stroke="#9c27b0" stroke-width="1.5" stroke-dasharray="5,5" />\n'
    
    return svg

def _generate_star_pattern(grid_size, cell_size, padding):
    """Generate a star Kolam pattern."""
    svg = '  <!-- Star Pattern -->\n'
    
    center_x = (grid_size // 2) * cell_size + padding
    center_y = (grid_size // 2) * cell_size + padding
    radius = (grid_size // 2) * cell_size * 0.8
    
    # Create star pattern
    svg += '  <path d="'
    num_points = 5
    for i in range(num_points * 2):
        angle = math.pi/2 + (i * math.pi / num_points)
        r = radius if i % 2 == 0 else radius * 0.4
        x = center_x + r * math.cos(angle)
        y = center_y + r * math.sin(angle)
        
        if i == 0:
            svg += f'M {x} {y} '
        else:
            svg += f'L {x} {y} '
    
    svg += 'Z" fill="none" stroke="#f44336" stroke-width="2" />\n'
    
    # Add inner star
    svg += '  <path d="'
    for i in range(num_points * 2):
        angle = math.pi/2 + (i * math.pi / num_points)
        r = radius * 0.6 if i % 2 == 0 else radius * 0.2
        x = center_x + r * math.cos(angle)
        y = center_y + r * math.sin(angle)
        
        if i == 0:
            svg += f'M {x} {y} '
        else:
            svg += f'L {x} {y} '
    
    svg += 'Z" fill="none" stroke="#ffc107" stroke-width="1.5" />\n'
    
    # Add connecting circles
    for i in range(num_points):
        angle = math.pi/2 + (i * 2 * math.pi / num_points)
        x = center_x + radius * 0.4 * math.cos(angle)
        y = center_y + radius * 0.4 * math.sin(angle)
        svg += f'  <circle cx="{x}" cy="{y}" r="3" fill="#3f51b5" />\n'
    
    return svg

def _generate_custom_pattern(grid_size, cell_size, padding, image_data):
    """
    Generate a custom pattern based on uploaded image.
    This is a placeholder for future ML integration.
    
    Args:
        image_data: Base64 encoded image data
    """
    svg = '  <!-- Custom Pattern (ML Ready) -->\n'
    
    center_x = (grid_size // 2) * cell_size + padding
    center_y = (grid_size // 2) * cell_size + padding
    radius = (grid_size // 2) * cell_size * 0.8
    
    # For now, just create a placeholder pattern
    # In the future, this would use ML to analyze the image and generate a pattern
    
    # Add a note about ML integration
    svg += f'  <text x="{center_x}" y="{center_y - 20}" text-anchor="middle" font-size="12">Custom Pattern</text>\n'
    svg += f'  <text x="{center_x}" y="{center_y}" text-anchor="middle" font-size="10">ML integration ready</text>\n'
    
    # Create a simple pattern as placeholder
    svg += '  <path d="'
    num_points = 12
    for i in range(num_points):
        angle = 2 * math.pi * i / num_points
        r = radius * (0.5 + 0.3 * math.sin(i * 3))
        x = center_x + r * math.cos(angle)
        y = center_y + r * math.sin(angle)
        
        if i == 0:
            svg += f'M {x} {y} '
        else:
            svg += f'L {x} {y} '
    
    svg += 'Z" fill="none" stroke="#795548" stroke-width="2" />\n'
    
    # Add a small thumbnail representation of the uploaded image
    # In a real implementation, this would be processed by ML
    svg += f'  <rect x="{center_x - 30}" y="{center_y + 30}" width="60" height="40" fill="#e0e0e0" stroke="#9e9e9e" />\n'
    svg += f'  <text x="{center_x}" y="{center_y + 55}" text-anchor="middle" font-size="8">Image Uploaded</text>\n'
    
    return svg
