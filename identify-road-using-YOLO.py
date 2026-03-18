from ultralytics import YOLO

# Load your trained model (or pretrained for testing)
model = YOLO("yolov8n.pt")  # replace with your trained model later

# Run detection + show image with rectangles
results = model("images\map1.png", show=True)