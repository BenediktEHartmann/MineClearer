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
        mask = cv2.inRange(hsv, (76, 80, 80), (80, 240, 240))

        # convert the frame to RGB colors
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

        # find contours of the green color through the mask
        dilated = cv2.dilate(mask, np.ones((3,3), np.uint8), iterations=1)
        countours,_ = cv2.findContours(dilated, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        # calculate bounding boxes for the contours
        contours = [cv2.boundingRect(c) for c in countours]

        # sort contours by area in descending order
        contours.sort(key=lambda x: x[2]*x[3], reverse=True)

        # take the dimensions of the largest contour
        x,y,w,h = contours[0]

        # calculate tile dimensions based on difficulty level
        if w < 500 and h < 400:
            # number of tiles in width and height
            tileAmountWidth = 10
            tileAmountHeight = 8
        elif w < 600 and h < 500:
            tileAmountWidth = 18
            tileAmountHeight = 14
        elif w > 600 and h > 500:
            tileAmountWidth = 24
            tileAmountHeight = 20
        else:
            raise Exception("Invalid difficulty level")

        # calculate the ROI and ensure that only the green area is included
        ROI = frame[y+1:y+h-1, x+1:x+w-1]
        width = ROI.shape[1]
        height = ROI.shape[0]

        # only necessary for checking purposes
        if dispImg:
            # draw bounding box for the largest contour
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.namedWindow("Live", cv2.WINDOW_NORMAL)
            cv2.resizeWindow("Live", 480, 720)
            cv2.imshow("Live", frame)
            cv2.imshow("Live", ROI)
            cv2.waitKey(0)
            cv2.destroyAllWindows()

        return ROI, tileAmountWidth, tileAmountHeight, width, height