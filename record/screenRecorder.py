import pyautogui
import cv2
import numpy as np

class ScreenRecorder:
    def __init__(self):
        self.screen_size = pyautogui.size()

    def recordGame(self, dispImg = False):

        # takes a screenshot of the main screen in RGB colors
        img = pyautogui.screenshot(region=(0, 0, self.screen_size.width, self.screen_size.height))
        frame = np.array(img)

        # creating a mask for the green color
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        mask = cv2.inRange(hsv, (76, 40, 40), (80, 255, 255))

        # convert the frame to RGB colors
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        if dispImg:
            cv2.namedWindow("Live", cv2.WINDOW_NORMAL)
            cv2.resizeWindow("Live", 480, 720)
            cv2.imshow("Live", frame)
            cv2.imshow("Mask", mask)
            cv2.waitKey(0)
            cv2.destroyAllWindows()



        return frame