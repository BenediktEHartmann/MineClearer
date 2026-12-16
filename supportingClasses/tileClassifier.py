import numpy as np

class TileClassifier:
    def __init__(self, roi, roiWidth, roiHeight, tileAmountWidth, tileAmountHeight):
        self.ROI = roi
        self.ROIWidth = roiWidth
        self.ROIHeight = roiHeight
        self.tileAmount = (tileAmountWidth, tileAmountHeight)
        # 0 is empty, 99 is flagged, 101 is unopened. 1 - 8 is number of adjacent mines
        self.tileClassifications = [0, 1, 2, 3, 4, 5, 6, 7, 8, 99, 101]
        # create a matrix of unopened tiles
        self.tileMatrix = np.ones((tileAmountWidth, tileAmountHeight))*self.tileClassifications[10]

    def classifyTiles(self):
        # calculate the amount of pixels per tile
        tileWidthPx = self.ROIWidth/self.tileAmount[0]
        tileHeightPx = self.ROIHeight/self.tileAmount[1]

        # calculate the centroid of each tile
        centroidWidth = round(tileWidthPx/2)
        centroidHeight = round(tileHeightPx/2)

        # iterate over the entire matrix to classify each tile
        for i in range(self.tileAmount[0]):
            for j in range(self.tileAmount[1]):
                # get the color of the centroid of the tile
                centroidColor = self.ROI[j*int(tileHeightPx)+centroidHeight][i*int(tileWidthPx)+centroidWidth]