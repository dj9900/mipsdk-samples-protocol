import av
import cv2
import mediapipe as mp
import numpy as np

def run_intrusion_detection(video_path: str, area_of_interest: list):
    """
    Runs intrusion detection on a video file using PyAV and MediaPipe.
    """
    mp_pose = mp.solutions.pose
    pose = mp_pose.Pose(min_detection_confidence=0.5, min_tracking_confidence=0.5)

    try:
        container = av.open(video_path)
    except OSError as e:
        print(f"Error opening video file: {e}")
        return

    for frame in container.decode(video=0):
        image = frame.to_ndarray(format='rgb24')
        results = pose.process(image)

        if results.pose_landmarks:
            for landmark in results.pose_landmarks.landmark:
                if landmark.visibility > 0.5:
                    x = landmark.x * image.shape[1]
                    y = landmark.y * image.shape[0]

                    aoi_polygon = np.array([[p['x'], p['y']] for p in area_of_interest], np.int32)

                    is_inside = cv2.pointPolygonTest(aoi_polygon, (int(x), int(y)), False)

                    if is_inside >= 0:
                        print(f"Intrusion detected at ({int(x)}, {int(y)})")
                        container.close()
                        pose.close()
                        return

    container.close()
    pose.close()
