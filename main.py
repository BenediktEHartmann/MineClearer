from supportingClasses.screenRecorder import ScreenRecorder
from supportingClasses.tileClassifier import TileClassifier

def main():
    recorder = ScreenRecorder()
    ROI, tileAmountWidth, tileAmountHeight, ROIwidth, ROIheight = recorder.recordGame(dispImg = False)

    tileClassifier = TileClassifier(ROI, ROIwidth, ROIheight, tileAmountWidth, tileAmountHeight)
    tileClassifier.classifyTiles()

if __name__ == '__main__':
    main()