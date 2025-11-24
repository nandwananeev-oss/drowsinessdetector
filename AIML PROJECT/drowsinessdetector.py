import cv2
import mediapipe as mp
import numpy as np
import time

try:
    import winsound
except ImportError:
    winsound = None

mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

def get_distance(point1, point2):
    return np.sqrt((point1.x - point2.x)**2 + (point1.y - point2.y)**2)

cap = cv2.VideoCapture(0)

print("System Started... Press 'q' to quit.")

while True:
    success, image = cap.read()
    if not success:
        continue

   
    image = cv2.flip(image, 1)
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    
    results = face_mesh.process(rgb_image)
    
    
    h, w, _ = image.shape

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            landmarks = face_landmarks.landmark
            left_eye_top = landmarks[159]
            left_eye_bottom = landmarks[145]
            right_eye_top = landmarks[386]
            right_eye_bottom = landmarks[374]
            left_dist = get_distance(left_eye_top, left_eye_bottom)
            right_dist = get_distance(right_eye_top, right_eye_bottom)

            cv2.circle(image, (int(left_eye_top.x * w), int(left_eye_top.y * h)), 3, (0, 255, 0), -1)
            cv2.circle(image, (int(left_eye_bottom.x * w), int(left_eye_bottom.y * h)), 3, (0, 255, 0), -1)
            cv2.circle(image, (int(right_eye_top.x * w), int(right_eye_top.y * h)), 3, (0, 255, 0), -1)
            cv2.circle(image, (int(right_eye_bottom.x * w), int(right_eye_bottom.y * h)), 3, (0, 255, 0), -1)

            if left_dist < 0.015 and right_dist < 0.015:
                cv2.putText(image, "WAKE UP!", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 3, (0, 0, 255), 5)
                cv2.putText(image, "DROWSINESS DETECTED", (50, 450), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 255), 2)
                
                if winsound:
                    winsound.Beep(1000, 200) 
            else:
                cv2.putText(image, "Status: Active", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    cv2.imshow('Driver Drowsiness Detection', image)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
