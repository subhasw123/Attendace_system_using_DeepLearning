import cv2
import os

def capture_faces(user_name):

    save_path = f"dataset/face_data/{user_name}"

    os.makedirs(save_path, exist_ok=True)

    cap = cv2.VideoCapture(0)

    count = 0

    while True:

        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Capture Faces", frame)

        file_name = f"{save_path}/{count}.jpg"

        cv2.imwrite(file_name, frame)

        count += 1

        if count >= 20:
            break

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()

    return save_path