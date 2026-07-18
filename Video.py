# -------------------------------------------------------
# Step 1: Import Required Libraries
# -------------------------------------------------------

# Import the pretrained YOLO model
from ultralytics import YOLO

# OpenCV package
import cv2

# -------------------------------------------------------
# Step 2: Load the YOLO Model
# -------------------------------------------------------

# Load pretrained model
model = YOLO("yolov8n.pt")

# -------------------------------------------------------
# Step 3: Specify Input Video
# -------------------------------------------------------

# r -> Raw String
# Prevents '\' from being treated as escape characters
input_path = r"sample.mp4"

# -------------------------------------------------------
# Step 4: Open the Video
# -------------------------------------------------------

# VideoCapture()
# Opens the specified video
cap = cv2.VideoCapture(input_path)

# -------------------------------------------------------
# Step 5: Read Video Frames
# -------------------------------------------------------

while True:

    # Read one frame

    # ret   -> True if frame exists
    # frame -> Current video frame
    ret, frame = cap.read()

    # Stop when the video ends
    if not ret:
        break

    # ---------------------------------------------------
    # Step 6: Perform Object Detection
    # ---------------------------------------------------

    results = model.predict(
        frame,
        verbose=True
    )

    # ---------------------------------------------------
    # Step 7: Draw Bounding Boxes
    # ---------------------------------------------------

    annotated_frame = results[0].plot()

    # ---------------------------------------------------
    # Step 8: Display the Output
    # ---------------------------------------------------

    cv2.imshow(
        "YOLO Video Detection",
        annotated_frame
    )

    # ---------------------------------------------------
    # Step 9: Exit the Program
    # ---------------------------------------------------

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -------------------------------------------------------
# Step 10: Release Resources
# -------------------------------------------------------

# Release the video file
cap.release()

# Close every OpenCV window
cv2.destroyAllWindows()