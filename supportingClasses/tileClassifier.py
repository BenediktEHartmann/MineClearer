

class TileClassifier:
    def __init__(self, roi, roiWidth, roiHeight, tileAmountWidth, tileAmountHeight):
        self.ROI = roi
        self.ROIWidth = roiWidth
        self.ROIHeight = roiHeight
        self.tileMatrix = (tileAmountWidth, tileAmountHeight)
        self.tileClassifications = []

    def classifyTiles(self):
        print(self.ROI.shape)