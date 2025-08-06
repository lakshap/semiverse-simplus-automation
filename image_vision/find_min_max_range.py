import cv2
import numpy as np
import os

def find_min_max_ranges(image_path):
    """Find min max range objects (blue colored) in an image."""
    if not os.path.exists(image_path):
        return []
    
    image = cv2.imread(image_path)
    if image is None:
        return []
    
    # Convert to HSV for better blue color detection
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    
    # Broader blue color range with threshold (not exact #0d6efd)
    # Covers various shades of blue
    lower_blue = np.array([90, 50, 50])
    upper_blue = np.array([130, 255, 255])
    
    blue_mask = cv2.inRange(hsv, lower_blue, upper_blue)
    
    # Find min max range objects (any shape)
    contours, _ = cv2.findContours(blue_mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    
    min_max_objects = []
    for contour in contours:
        area = cv2.contourArea(contour)
        if area > 1:  # Filter small objects
            M = cv2.moments(contour)
            if M["m00"] != 0:
                cx = int(M["m10"] / M["m00"])
                cy = int(M["m01"] / M["m00"])
                min_max_objects.append((cx, cy))
                print(f"Min max range object found at: ({cx}, {cy})")
    
    return min_max_objects

def find_blue_triangles(image_path):
    """Backward compatibility function."""
    return find_min_max_ranges(image_path)

def create_min_max_range_highlighted_image(image_path, coordinates, output_path):
    """Create an image with min max range objects highlighted."""
    image = cv2.imread(image_path)
    if image is None:
        return
    
    highlighted_image = image.copy()
    
    # Draw visual markers for min max range objects
    for i, (x, y) in enumerate(coordinates, 1):
        cv2.circle(highlighted_image, (x, y), 12, (255, 0, 0), 3)  # Blue circle
        cv2.circle(highlighted_image, (x, y), 3, (255, 255, 0), -1)  # Cyan center
        
        label = f"Range {i}: ({x},{y})"
        cv2.putText(highlighted_image, label, (x + 15, y - 15), 
                   cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 0, 0), 2)
    
    cv2.imwrite(output_path, highlighted_image)
    print(f"Min max range objects highlighted image saved: {output_path}")

def main():
    """Test the min max range object detection."""
    image_path = os.path.join("test-results", "measurement_setup2.png")
    
    print(f"Looking for min max range objects in: {image_path}")
    coordinates = find_min_max_ranges(image_path)
    
    if coordinates:
        print(f"Found {len(coordinates)} min max range object(s):")
        for i, (x, y) in enumerate(coordinates, 1):
            print(f"  Range {i}: x={x}, y={y}")
        
        # Create highlighted image
        highlighted_path = os.path.join("test-results", "min_max_ranges_highlighted.png")
        create_min_max_range_highlighted_image(image_path, coordinates, highlighted_path)
    else:
        print("No min max range objects found")
        print("\nTips for detection:")
        print("- Uses broad blue threshold (not exact color match)")
        print("- Detects blue hues from 90-130 in HSV")
        print("- Objects should have minimum area > 1 pixel")
        print("- Check if objects are blue-ish in color")

if __name__ == "__main__":
    main()
