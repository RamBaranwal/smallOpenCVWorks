# -------------------------------------------------------
# Step 1: Import Required Libraries
# -------------------------------------------------------

# Import the pretrained YOLO model
from ultralytics import YOLO

# cv2 -> OpenCV package used for image and video processing
import cv2

# -------------------------------------------------------
# Step 2: Load the YOLO Model
# -------------------------------------------------------

# Load the pretrained YOLOv8 Nano model
# You can replace it with yolov10.pt if available
model = YOLO("yolov8n.pt")

# -------------------------------------------------------
# Step 3: Open the Webcam
# -------------------------------------------------------

# VideoCapture()
# 0 -> Default Laptop Webcam
# 1 -> External Webcam
cap = cv2.VideoCapture(0)

# -------------------------------------------------------
# Step 4: Start Reading Webcam Frames
# -------------------------------------------------------

# Infinite loop
# Runs until 'q' is pressed
while True:

    # Read one frame from the webcam
    #
    # ret   -> True if frame captured successfully
    # frame -> Current webcam image
    ret, frame = cap.read()

    # If webcam is disconnected or frame isn't captured
    if not ret:
        break

    # ---------------------------------------------------
    # Step 5: Perform Object Detection
    # ---------------------------------------------------

    # predict()
    #
    # frame         -> Current webcam image
    # verbose=True  -> Shows prediction logs
    # verbose=False -> Hides prediction logs
    results = model.predict(frame, verbose=True)

    # ---------------------------------------------------
    # Step 6: Draw Bounding Boxes
    # ---------------------------------------------------

    # plot()
    #
    # Draws:
    # • Bounding Boxes
    # • Object Labels
    # • Confidence Scores
    annotated_frame = results[0].plot()

    # ---------------------------------------------------
    # Step 7: Display the Result
    # ---------------------------------------------------

    cv2.imshow(
        "YOLO Webcam Detection",
        annotated_frame
    )

    # ---------------------------------------------------
    # Step 8: Exit Program
    # ---------------------------------------------------

    # waitKey(1)
    # Waits 1 millisecond

    # ord('q')
    # ASCII value of 'q'

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -------------------------------------------------------
# Step 9: Release Resources
# -------------------------------------------------------

# Release webcam
cap.release()

# Close every OpenCV window
cv2.destroyAllWindows()