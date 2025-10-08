import os
import cv2
import glob

def save_selected_frames(video_path, frames_output_dir, frame_numbers):
    os.makedirs(frames_output_dir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    frame_idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if frame_idx in frame_numbers:
            frame_path = os.path.join(frames_output_dir, f"{frame_idx:06d}.jpg")
            cv2.imwrite(frame_path, frame)
        frame_idx += 1
    cap.release()