#!/usr/bin/env python3
"""Cut the labelled medicine bottle (refs/medicine_prograf_ar.jpg) out as refs/bottle_prograf_cut.png, to paste into new pictures (Gemini draws the label wrong)."""
import os, cv2, numpy as np
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/refs/'
im = cv2.imread(R + 'medicine_prograf_ar.jpg'); k = 1536 / 1116
P = [(240,615),(300,592),(420,580),(560,577),(700,580),(820,592),(878,615),(882,735),(888,750),(886,775),(858,790),(830,812),(832,1165),(858,1190),(872,1240),(860,1310),(832,1385),(832,1605),(827,1680),(790,1705),(690,1722),(560,1727),(430,1720),(325,1700),(292,1675),(290,1340),(268,1260),(270,1210),(292,1165),(289,875),(245,825),(250,785),(229,775),(231,745),(239,735)]
p = (np.array(P) * k).astype(np.int32); m = np.zeros(im.shape[:2], np.uint8); cv2.fillPoly(m, [p], 255)
e = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (r, r))
ins, out = cv2.erode(m, e(33)), cv2.dilate(m, e(25))
g = np.full(m.shape, cv2.GC_BGD, np.uint8); g[out > 0] = cv2.GC_PR_BGD; g[m > 0] = cv2.GC_PR_FGD; g[ins > 0] = cv2.GC_FGD
cv2.grabCut(im, g, None, np.zeros((1, 65)), np.zeros((1, 65)), 4, cv2.GC_INIT_WITH_MASK)
a = np.where((g == 1) | (g == 3), 255, 0).astype(np.uint8)
a = cv2.morphologyEx(cv2.morphologyEx(a, cv2.MORPH_OPEN, e(9)), cv2.MORPH_CLOSE, e(15))
a = cv2.GaussianBlur(cv2.erode(a, e(3)), (0, 0), 1.6)
x, y, w, h = cv2.boundingRect((a > 8).astype(np.uint8))
cv2.imwrite(R + 'bottle_prograf_cut.png', np.dstack([im, a])[y:y+h, x:x+w]); print(w, h)
