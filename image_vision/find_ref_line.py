import cv2
import numpy as np
import os
import math
from .find_min_max_range import find_min_max_ranges

def find_ref_line_coordinates(image_path):  
    if not os.path.exists(image_path):
        return []
    
    image = cv2.imread(image_path)
    if image is None:
        return []
    
    # Convert to HSV for better red color detection
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
    # Red color ranges for #dc3545 (220, 53, 69 in RGB)
    # More specific range for this exact red color
    lower_red1 = np.array([0, 120, 50])
    upper_red1 = np.array([8, 255, 255])
    lower_red2 = np.array([172, 120, 50])
    upper_red2 = np.array([180, 255, 255])
    
    mask1 = cv2.inRange(hsv, lower_red1, upper_red1)
    mask2 = cv2.inRange(hsv, lower_red2, upper_red2)
    red_mask = mask1 + mask2
    
    # Find red objects and calculate their centers
    contours, _ = cv2.findContours(red_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    red_dots = []
    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 5:
            M = cv2.moments(contour)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                red_dots.append((cx, cy))
    
    return red_dots

# Backward compatibility function
def find_red_dot_coordinates(image_path):
    """Backward compatibility function."""
    return find_ref_line_coordinates(image_path)

def calculate_distance(point1, point2):
    """Calculate Euclidean distance between two points."""
    return math.sqrt((point1[0] - point2[0])**2 + (point1[1] - point2[1])**2)

def analyze_distances(image_path):
    """Analyze distances between ref line and min max ranges."""
    ref_line_coords = find_ref_line_coordinates(image_path)
    min_max_ranges = find_min_max_ranges(image_path)
    
    if not ref_line_coords or len(min_max_ranges) < 2:
        print(f"Found {len(ref_line_coords)} ref line and {len(min_max_ranges)} min max ranges")
        return None
    
    ref_line = ref_line_coords[0]
    range1 = min_max_ranges[0]
    range2 = min_max_ranges[1]
    
    distance1 = calculate_distance(ref_line, range1)
    distance2 = calculate_distance(ref_line, range2)
    
    print(f"Ref line: {ref_line}")
    print(f"Min max range 1: {range1}, Distance: {distance1:.2f}")
    print(f"Min max range 2: {range2}, Distance: {distance2:.2f}")
    
    return {
        'ref_line': ref_line,
        'ranges': [range1, range2],
        'distances': [distance1, distance2]
    }

def create_highlighted_image(image_path, ref_line_coordinates, range_coordinates, output_path):
    image = cv2.imread(image_path)
    if image is None:
        return
    
    highlighted_image = image.copy()
    
    # Draw visual markers for ref line
    for i, (x, y) in enumerate(ref_line_coordinates, 1):
        cv2.circle(highlighted_image, (x, y), 15, (0, 255, 0), 3)  # Green circle
        cv2.circle(highlighted_image, (x, y), 3, (0, 255, 255), -1)  # Yellow center
        
        label = f"Ref {i}: ({x},{y})"
        cv2.putText(highlighted_image, label, (x + 20, y - 10), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)
    
    # Draw visual markers for min max ranges
    for i, (x, y) in enumerate(range_coordinates, 1):
        cv2.circle(highlighted_image, (x, y), 12, (255, 0, 0), 3)  # Blue circle
        cv2.circle(highlighted_image, (x, y), 3, (255, 255, 0), -1)  # Cyan center
        
        label = f"Range {i}: ({x},{y})"
        cv2.putText(highlighted_image, label, (x + 20, y + 25), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
    
    # Draw distance lines if we have ref line and ranges
    if ref_line_coordinates and len(range_coordinates) >= 2:
        ref_line = ref_line_coordinates[0]
        for i, range_obj in enumerate(range_coordinates[:2], 1):
            cv2.line(highlighted_image, ref_line, range_obj, (0, 0, 255), 2)  # Red line
            
            # Calculate and display distance
            distance = calculate_distance(ref_line, range_obj)
            mid_x = (ref_line[0] + range_obj[0]) // 2
            mid_y = (ref_line[1] + range_obj[1]) // 2
            cv2.putText(highlighted_image, f"D{i}: {distance:.1f}", (mid_x, mid_y), 
                       cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 0, 255), 2)
    
    cv2.imwrite(output_path, highlighted_image)

def drag_ref_line_down(page, canvas_locator, coordinates, pixels_down=200):
    if not coordinates:
        return
    
    x, y = coordinates[0]
    new_y = y + pixels_down
    
    # Convert canvas coordinates to absolute page coordinates
    canvas_box = canvas_locator.bounding_box()
    if not canvas_box:
        return
    
    abs_x = canvas_box['x'] + x
    abs_y = canvas_box['y'] + y
    abs_new_y = canvas_box['y'] + new_y
    
    # Perform drag operation on canvas
    canvas_locator.hover(position={'x': x, 'y': y})
    page.wait_for_timeout(500)
    
    page.mouse.move(abs_x, abs_y)
    page.mouse.down()
    page.mouse.move(abs_x, abs_new_y, steps=20)
    page.mouse.up()
    
    return (x, new_y)

# Backward compatibility function
def drag_red_dot_down(page, canvas_locator, coordinates, pixels_down=200):
    """Backward compatibility function."""
    return drag_ref_line_down(page, canvas_locator, coordinates, pixels_down)

def main():
    image_path = os.path.join("test-results", "measurement_setup2.png")
    
    # Analyze before image
    print("=== BEFORE DRAG ANALYSIS ===")
    before_analysis = analyze_distances(image_path)
    
    if before_analysis:
        ref_line_coords = [before_analysis['ref_line']]
        range_coords = before_analysis['ranges']
        
        highlighted_before = os.path.join("test-results", "analysis_before.png")
        create_highlighted_image(image_path, ref_line_coords, range_coords, highlighted_before)
        print(f"Before analysis image saved: {highlighted_before}")
        
        # Check after drag image if it exists
        after_image_path = os.path.join("test-results", "measurement_setup_after_drag.png")
        if os.path.exists(after_image_path):
            print("\n=== AFTER DRAG ANALYSIS ===")
            after_analysis = analyze_distances(after_image_path)
            
            if after_analysis:
                ref_line_coords_after = [after_analysis['ref_line']]
                range_coords_after = after_analysis['ranges']
                
                highlighted_after = os.path.join("test-results", "analysis_after.png")
                create_highlighted_image(after_image_path, ref_line_coords_after, range_coords_after, highlighted_after)
                print(f"After analysis image saved: {highlighted_after}")
                
                # Compare distances
                print("\n=== DISTANCE COMPARISON ===")
                for i in range(2):
                    before_dist = before_analysis['distances'][i]
                    after_dist = after_analysis['distances'][i]
                    diff = abs(before_dist - after_dist)
                    print(f"Range {i+1}: Before={before_dist:.2f}, After={after_dist:.2f}, Diff={diff:.2f}")
                
                if max(abs(before_analysis['distances'][i] - after_analysis['distances'][i]) for i in range(2)) < 5:
                    print("✓ Distances maintained after drag (within 5px tolerance)")
                else:
                    print("✗ Distances changed significantly after drag")
        else:
            print(f"After-drag image not found: {after_image_path}")
    else:
        print("Could not find required objects (1 ref line + 2 min max ranges)")

if __name__ == "__main__":
    main()
