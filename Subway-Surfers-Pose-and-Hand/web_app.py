from flask import Flask, Response, render_template
import cv2
import mediapipe as mp
import time
import numpy as np

app = Flask(__name__)

mp_draw = mp.solutions.drawing_utils
mp_hand = mp.solutions.hands

tipIds = [4, 8, 12, 16, 20]

video = cv2.VideoCapture(0)

def generate_frames():
    with mp_hand.Hands(min_detection_confidence=0.5, min_tracking_confidence=0.5) as hands:
        while True:
            ret, image = video.read()
            if not ret:
                break
            image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
            image.flags.writeable = False
            results = hands.process(image)
            image.flags.writeable = True
            image = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
            lmList = []
            text = ''
            if results.multi_hand_landmarks:
                for idx, classification in enumerate(results.multi_handedness):
                    if classification.classification[0].index == idx:
                        label = classification.classification[0].label
                        text = '{}'.format(label)
                    else:
                        label = classification.classification[0].label
                        text = '{}'.format(label)
                for hand_landmark in results.multi_hand_landmarks:
                    myHands = results.multi_hand_landmarks[0]
                    for id, lm in enumerate(myHands.landmark):
                        h, w, c = image.shape
                        cx, cy = int(lm.x * w), int(lm.y * h)
                        lmList.append([id, cx, cy])
                    mp_draw.draw_landmarks(image, hand_landmark, mp_hand.HAND_CONNECTIONS)
            fingers = []

            if len(lmList) != 0:
                if lmList[tipIds[0]][1] > lmList[tipIds[0] - 1][1]:
                    fingers.append(1)
                else:
                    fingers.append(0)
                for id in range(1, 5):
                    if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2]:
                        fingers.append(1)
                    else:
                        fingers.append(0)
                total = fingers.count(1)
                if total == 4 and text == "Right":
                    cv2.rectangle(image, (400, 300), (600, 425), (255, 255, 255), cv2.FILLED)
                    cv2.putText(image, "LEFT", (400, 375), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 5)
                elif total == 5 and text == "Left":
                    cv2.rectangle(image, (400, 300), (600, 425), (255, 255, 255), cv2.FILLED)
                    cv2.putText(image, "RIGHT", (400, 375), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)
                elif total == 1:
                    cv2.rectangle(image, (400, 300), (600, 425), (255, 255, 255), cv2.FILLED)
                    cv2.putText(image, "UP", (400, 375), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)
                elif total == 0:
                    cv2.rectangle(image, (400, 300), (600, 425), (255, 255, 255), cv2.FILLED)
                    cv2.putText(image, "DOWN", (400, 375), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)

            ret, buffer = cv2.imencode('.jpg', image)
            frame = buffer.tobytes()
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')

if __name__ == '__main__':
    app.run(debug=True)