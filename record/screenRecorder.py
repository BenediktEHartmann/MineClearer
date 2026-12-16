import pyautogui
import cv2
import numpy as np

class ScreenRecorder:
    def __init__(self):
        self.screen_size = pyautogui.size()
        self.fps = 60.0
        self.codec = cv2.VideoWriter_fourcc(*'XVID')
        self.out = cv2.VideoWriter('output.avi', self.codec, self.fps, self.screen_size)
        self.filename = 'Recording.avi'

    def record(self):
        cv2.namedWindow("Live", cv2.WINDOW_NORMAL)
        cv2.resizeWindow("Live", 480, 720)

        while True:
            # limited to main screen
            img = pyautogui.screenshot(region=(0, 0, self.screen_size.width, self.screen_size.height))
            frame = np.array(img)
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            self.out.write(frame)
            cv2.imshow("Live", frame)
            if cv2.waitKey(1) == ord('q'):
                break

        self.out.release()
        cv2.destroyAllWindows()