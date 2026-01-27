import cv2
import numpy as np
threshold=0.8
template=cv2.imread('./pic_template/clocktemp.png')
orgin_frame=cv2.imread('./jypic/kaishixiazhu_13s.jpg')
resize_orgin=cv2.resize(orgin_frame,None,fx=0.4,fy=0.4)
test_frame=orgin_frame[1100:1200,830:1200]


resize_gray = cv2.cvtColor(resize_orgin, cv2.COLOR_BGR2GRAY)
template_gray = cv2.cvtColor(template, cv2.COLOR_BGR2GRAY)
orgin_gray=cv2.cvtColor(orgin_frame,cv2.COLOR_BGR2GRAY)

ret,bin_template=cv2.threshold(template_gray,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
ret2,bin_resize=cv2.threshold(resize_gray,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
ret3,bin_orgin=cv2.threshold(orgin_gray,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)






result = cv2.matchTemplate(bin_resize, bin_template, cv2.TM_CCOEFF_NORMED)
min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)

topleft=max_loc
rectx,recty=topleft


print(rectx,recty,max_val)

h,w=bin_template.shape
while True:
    cv2.rectangle(resize_orgin,(rectx,recty),(rectx+w,recty+h),(255,0,0),4,4)
    cv2.imshow('kaishixiazhu',bin_template)
    cv2.imshow('orgin',bin_resize)
    cv2.imshow('resize_windows',resize_orgin)

    cv2.waitKey(100)  