from ultralytics import YOLO

# cv2 -> package
import cv2
model = YOLO("yolov8n.pt")
from streamlit_webrtc import webrtc_streamer, VideoProcessorBase
import av
import streamlit as st

# design the page

st.set_page_config(page_title = "YOLO MODEL APP", layout = "wide")
st.title("YOLO Real time Detection: ")

class YOLOProcessor(VideoProcessorBase):
    def recv(self, frame):
        img = frame.to_ndarray(format = "bgr24")
        
        results = model.predict(img, verbose = False)
        annoted_frame = results[0].plot()
        
        return av.VideoFrame.from_ndarray(
            annoted_frame,format = "bgr24"
        )
        
#web stream
webrtc_streamer(
    key="yolo",
    video_processor_factory=YOLOProcessor
)

# r -> raw
#    input_path = r"15861438_2160_3840_30fps.mp4"

# capture the images (cap)
#    cap = cv2.VideoCapture(input_path)
#cap = cv2.VideoCapture(0)

#    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
#    height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

# FPS  -> frame per second
#    fps = int(cap.get(cv2.CAP_PROP_FPS))

#    output_path = "output.mp4"

# four character code  {here it is representing .mp4} dont use other
#    fourcc = cv2.VideoWriter_fourcc(*"mp4v")           # (*"...") -> unpacking any variable

#    out = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

#while True:
    #ret,frame = cap.read()
    
    #if not ret :
        #break
    #     results = model.predict(frame, verbose=True)     # to see the output we make verbose -> true otherwise false
    #     annoted_frame = results[0].plot()
    #     out.write(annoted_frame)
    #     cv2.imshow("YOLOv10 Video Detection", annoted_frame)
    #results = model.predict(frame, verbose = True)
    #annoted_frame = results[0].plot()
    #cv2.imshow("YOLO MODEL DETECTION", annoted_frame)
    
    # Press 'q' to quit
    #if cv2.waitKey(1) & 0xFF == ord('q'):
        #break
    
#cap.release()
#    out.release()
#cv2.destroyAllWindows()
#    print(f"Output saves to {output_path}")