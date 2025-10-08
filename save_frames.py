import os
import cv2

def resize_frame(frame, width, height):
    """Resize a frame to the specified width and height."""
    return cv2.resize(frame, (width, height))

def save_selected_frames(video_path, frames_output_dir, frame_numbers, resize_to=None):
    """Extract and save selected frames from a video file."""
    os.makedirs(frames_output_dir, exist_ok=True)
    cap = cv2.VideoCapture(video_path)
    frame_idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        if frame_idx in frame_numbers:
            if resize_to:
                frame = resize_frame(frame, resize_to[0], resize_to[1])
            frame_path = os.path.join(frames_output_dir, f"{frame_idx:06d}.jpg")
            cv2.imwrite(frame_path, frame)
        frame_idx += 1
    cap.release()