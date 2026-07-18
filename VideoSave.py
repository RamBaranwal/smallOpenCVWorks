# -------------------------------------------------------
# Step 1: Import Required Libraries
# -------------------------------------------------------

from ultralytics import YOLO
import cv2

# -------------------------------------------------------
# Step 2: Load YOLO Model
# -------------------------------------------------------

model = YOLO("yolov8n.pt")

# -------------------------------------------------------
# Step 3: Open Input Video
# -------------------------------------------------------

input_path = r"sample.mp4"

cap = cv2.VideoCapture(input_path)

# -------------------------------------------------------
# Step 4: Get Video Information
# -------------------------------------------------------

# Width of video
width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))

# Height of video
height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# FPS -> Frames Per Second
fps = int(cap.get(cv2.CAP_PROP_FPS))

# -------------------------------------------------------
# Step 5: Create Output Video
# -------------------------------------------------------

output_path = "output.mp4"

# FourCC
#
# Four Character Code
# Used to specify the video codec
#
# mp4v -> Codec for MP4 videos
#
# * -> Unpacking Operator
fourcc = cv2.VideoWriter_fourcc(*"mp4v")

# Create VideoWriter object
out = cv2.VideoWriter(
    output_path,
    fourcc,
    fps,
    (width, height)
)

# -------------------------------------------------------
# Step 6: Process Frames
# -------------------------------------------------------

while True:

    ret, frame = cap.read()

    if not ret:
        break

    # Detect objects
    results = model.predict(
        frame,
        verbose=True
    )

    # Draw detections
    annotated_frame = results[0].plot()

    # Save processed frame
    out.write(annotated_frame)

    # Display processed frame
    cv2.imshow(
        "YOLO Video Detection",
        annotated_frame
    )

    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# -------------------------------------------------------
# Step 7: Release Resources
# -------------------------------------------------------

cap.release()

# Save the output video
out.release()

# Close all windows
cv2.destroyAllWindows()

# Display output path
print(f"Output saved to {output_path}")