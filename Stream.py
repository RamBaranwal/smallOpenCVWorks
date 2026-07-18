# -------------------------------------------------------
# Step 1: Import Required Libraries
# -------------------------------------------------------

# Import the pretrained YOLO model from the Ultralytics package
from ultralytics import YOLO

# Streamlit -> Used to build the web application
import streamlit as st

# WebRTC -> Provides live webcam streaming inside Streamlit
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase

# AV -> Converts video frames between WebRTC and OpenCV formats
import av

# -------------------------------------------------------
# Step 2: Load the YOLO Model
# -------------------------------------------------------

# Load the pretrained YOLO model
# yolov8n.pt -> Nano version (fastest and smallest)
model = YOLO("yolov8n.pt")

# -------------------------------------------------------
# Step 3: Design the Web Page
# -------------------------------------------------------

# Configure the webpage
# page_title -> Browser tab title
# layout="wide" -> Uses the full browser width
st.set_page_config(
    page_title="YOLO MODEL APP",
    layout="wide"
)

# Display heading on the webpage
st.title("YOLO Real-Time Object Detection")

# Optional description
st.write("Detect objects from your webcam using YOLOv8.")

# -------------------------------------------------------
# Step 4: Create Video Processor Class
# -------------------------------------------------------

# VideoProcessorBase is inherited
# It continuously receives webcam frames
class YOLOProcessor(VideoProcessorBase):

    # recv() is automatically called
    # every time a new webcam frame arrives
    def recv(self, frame):

        # Convert AV VideoFrame into NumPy(OpenCV) image

        # frame      -> AV VideoFrame
        # to_ndarray -> Converts frame into NumPy array
        # bgr24      -> OpenCV's default color format
        img = frame.to_ndarray(format="bgr24")

        # ---------------------------------------------------
        # Step 5: Perform Object Detection
        # ---------------------------------------------------

        # predict()
        # img -> Current webcam image
        # verbose=False -> Hide prediction logs
        # verbose=True  -> Show prediction logs
        results = model.predict(img, verbose=False)

        # ---------------------------------------------------
        # Step 6: Draw Bounding Boxes
        # ---------------------------------------------------

        # plot()
        # Automatically draws:
        # • Bounding Boxes
        # • Class Labels
        # • Confidence Scores
        annotated_frame = results[0].plot()

        # ---------------------------------------------------
        # Step 7: Return Processed Frame
        # ---------------------------------------------------

        # Convert NumPy image back into AV VideoFrame
        # so WebRTC can display it in the browser
        return av.VideoFrame.from_ndarray(
            annotated_frame,
            format="bgr24"
        )

# -------------------------------------------------------
# Step 8: Start Webcam Streaming
# -------------------------------------------------------

# webrtc_streamer()
# Starts the webcam inside Streamlit

webrtc_streamer(

    # Unique ID for this webcam stream
    key="yolo",

    # Every captured frame is sent to YOLOProcessor
    video_processor_factory=YOLOProcessor
)