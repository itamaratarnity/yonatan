import cv2
import numpy as np

image = cv2.imread("images\map1.jpg")
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Define road color range (tune this!)
lower = np.array([0, 0, 165])
upper = np.array([180, 35, 215])

mask = cv2.inRange(hsv, lower, upper)

# Find contours
contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

for cnt in contours:
    x, y, w, h = cv2.boundingRect(cnt)
    if w * h > 500:
        cv2.rectangle(image, (x, y), (x+w, y+h), (255, 0, 0), 2)

cv2.imshow("Road Detection", image)
cv2.waitKey(0)
cv2.destroyAllWindows()