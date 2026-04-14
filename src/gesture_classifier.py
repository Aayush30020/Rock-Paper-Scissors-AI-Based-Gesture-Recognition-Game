class GestureClassifier:
    def __init__(self):
        self.tip_ids = [4, 8, 12, 16, 20]

    def get_gesture(self, landmarks):
        if not landmarks:
            return "No Hand"

        lm = landmarks[0]
        fingers = []

        tip_ids = self.tip_ids

        # Thumb
        if lm[tip_ids[0]].x > lm[tip_ids[0] - 1].x:
            fingers.append(1)
        else:
            fingers.append(0)

        # Other fingers
        for i in range(1, 5):
            if lm[tip_ids[i]].y < lm[tip_ids[i] - 2].y:
                fingers.append(1)
            else:
                fingers.append(0)

        # Rock
        if fingers[1:] == [0, 0, 0, 0]:
            return "Rock"

        # Paper
        if fingers[1:] == [1, 1, 1, 1]:
            return "Paper"

        # Scissors
        if fingers[1] == 1 and fingers[2] == 1 and fingers[3] == 0 and fingers[4] == 0:
            return "Scissors"

        return "Unknown"