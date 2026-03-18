import numpy as np
import cv2

# Example: gray road in RGB
rgb_color = np.uint8([[[260, 200, 200]]])

# Convert to HSV
hsv_color = cv2.cvtColor(rgb_color, cv2.COLOR_RGB2HSV)

print(hsv_color)