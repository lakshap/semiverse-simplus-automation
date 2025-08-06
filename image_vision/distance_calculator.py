import math
import os
from .find_ref_line import find_red_dot_coordinates as find_ref_line_coordinates
from .find_min_max_range import find_blue_triangles as find_min_max_ranges

def calculate_distance(point1, point2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)

def calculate_distances_from_ref_line_to_all_ranges(ref_line_coord, min_max_range_coords):
    """Calculate distances from ref line to all min max range objects."""
    distances = []
    
    for i, range_coord in enumerate(min_max_range_coords):
        distance = calculate_distance(ref_line_coord, range_coord)
        distances.append({
            'range_index': i + 1,
            'range_coord': range_coord,
            'distance': distance
        })
    
    return distances

def analyze_ref_line_to_range_distances(image_path):
    """Get distances from ref line to all min max range objects."""
    print(f"Analyzing distances in: {image_path}")
    
    ref_line_coords = find_ref_line_coordinates(image_path)
    min_max_range_coords = find_min_max_ranges(image_path)
    
    print(f"Found {len(ref_line_coords)} ref line(s) and {len(min_max_range_coords)} min max range object(s)")
    
    if not ref_line_coords:
        print("No ref line found")
        return None
    
    if not min_max_range_coords:
        print("No min max range objects found")
        return None
    
    # Use first ref line
    ref_line = ref_line_coords[0]
    distances = calculate_distances_from_ref_line_to_all_ranges(ref_line, min_max_range_coords)
    
    print(f"\nDistances from ref line at {ref_line}:")
    for dist_info in distances:
        range_coord = dist_info['range_coord']
        distance = dist_info['distance']
        print(f"  Range {dist_info['range_index']} at {range_coord}: {distance:.2f} pixels")
    
    return {
        'ref_line_coord': ref_line,
        'min_max_range_coords': min_max_range_coords,
        'distances': distances
    }

def main():
    """Calculate distances from ref line to all min max range objects."""
    image_path = os.path.join("test-results", "measurement_setup2.png")
    analysis = analyze_ref_line_to_range_distances(image_path)
    
    if analysis:
        print(f"\nSummary: {len(analysis['distances'])} distance calculations completed")
    else:
        print("Could not calculate distances - missing ref line or min max range objects")

if __name__ == "__main__":
    main()
