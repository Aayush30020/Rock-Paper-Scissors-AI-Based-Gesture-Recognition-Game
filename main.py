import cv2
import time
import numpy as np
import os

from src.hand_detector import HandDetector
from src.gesture_classifier import GestureClassifier
from src.game_logic import GameLogic

# -------- FIXED IMAGE PATH (WORKS AFTER MOVING FOLDER) --------
base_path = os.path.dirname(__file__)

rock_img = cv2.imread(os.path.join(base_path, "assets/images/rock.png"))
paper_img = cv2.imread(os.path.join(base_path, "assets/images/paper.png"))
scissors_img = cv2.imread(os.path.join(base_path, "assets/images/scissors.png"))

# Resize images safely
rock_img = cv2.resize(rock_img, (150, 150))
paper_img = cv2.resize(paper_img, (150, 150))
scissors_img = cv2.resize(scissors_img, (150, 150))


def get_image(choice):
    if choice == "Rock":
        return rock_img
    elif choice == "Paper":
        return paper_img
    elif choice == "Scissors":
        return scissors_img
    return None


# -------- INITIALIZATION --------
detector = HandDetector()
classifier = GestureClassifier()
game = GameLogic()

cap = cv2.VideoCapture(0)

start_time = time.time()
round_delay = 3

user_choice = ""
computer_choice = ""
round_result = ""

user_score = 0
computer_score = 0


while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera not working")
        break

    frame = cv2.flip(frame, 1)

    # Detect hand
    frame, landmarks = detector.find_hands(frame)

    current_time = time.time()

    # -------- COUNTDOWN --------
    if current_time - start_time < round_delay:
        countdown = int(round_delay - (current_time - start_time))

        cv2.putText(frame, str(countdown), (280, 300),
                    cv2.FONT_HERSHEY_SIMPLEX, 4, (0, 255, 255), 5)

    else:
        user_choice = classifier.get_gesture(landmarks)

        if user_choice not in ["Unknown", "No Hand"]:
            computer_choice = game.get_computer_choice()
            round_result = game.get_winner(user_choice, computer_choice)

            if round_result == "You Win":
                user_score += 1
            elif round_result == "Computer Wins":
                computer_score += 1

            start_time = time.time()

    # -------- UI PANEL --------
    cv2.rectangle(frame, (0, 0), (640, 150), (30, 30, 30), -1)

    # Choices text
    cv2.putText(frame, f'You: {user_choice}', (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.putText(frame, f'Computer: {computer_choice}', (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 100, 0), 2)

    # Result color
    if round_result == "You Win":
        color = (0, 255, 0)
    elif round_result == "Computer Wins":
        color = (0, 0, 255)
    else:
        color = (0, 255, 255)

    cv2.putText(frame, f'Result: {round_result}', (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    # -------- SCOREBOARD --------
    cv2.putText(frame, f'{user_score} : {computer_score}', (440, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.5, (255, 255, 255), 3)

    cv2.putText(frame, 'YOU', (445, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

    cv2.putText(frame, 'CPU', (530, 100),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 100, 0), 2)

    # -------- SHOW IMAGES --------
    user_img = get_image(user_choice)
    comp_img = get_image(computer_choice)

    if user_img is not None:
        frame[200:350, 50:200] = user_img

    if comp_img is not None:
        frame[200:350, 400:550] = comp_img

    # Labels below images
    cv2.putText(frame, "YOU", (80, 380),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    cv2.putText(frame, "CPU", (430, 380),
                cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 100, 0), 2)

    # Instructions
    cv2.putText(frame, 'Press R to Reset | Q to Quit', (140, 450),
                cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

    # -------- DISPLAY --------
    cv2.imshow("Rock Paper Scissors AI", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('r'):
        user_score = 0
        computer_score = 0

    if key == ord('q'):
        break


cap.release()
cv2.destroyAllWindows()