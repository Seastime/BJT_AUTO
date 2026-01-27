from shapely.ops import orient
import eightRegionsOcrClass
MONITOR_REGIONS = [
    (215, 1280, 50, 50),  # table0_red
    (355, 1280, 50, 50),  # table0_blue
    (745, 1280, 50, 50),  # table1_red
    (875, 1280, 50, 50),  # table1_blue
    (215, 1850, 50, 50),  # table2_red
    (355, 1850, 50, 50),  # table2_blue
    (745, 1850, 50, 50),  # table3_red
    (875, 1850, 50, 50),  # table3_blue
]
w,h=50,50
import cv2
#orginal=cv2.imread('./renoOrgin/tablelist.jpg')
orginal=cv2.imread('./renoOrgin/total_tableList_real.jpg')
table1_red=orginal[1280:1280+h,220:220+w]
table1_blue=orginal[1280:1280+h,355:355+w]
table2_red=orginal[1280:1280+h,747:747+w]
table2_blue=orginal[1280:1280+h,878:878+w]
table3_red=orginal[1850:1850+h,224:224+w]
table3_blue=orginal[1850:1850+h,355:355+w]
table4_red=orginal[1850:1850+h,747:747+w]
table4_blue=orginal[1850:1850+h,880:880+w]
#cv2.imshow('orginal',orginal)
# cv2.imshow('table1_red',table1_red)
# cv2.imshow('table1_blue',table1_blue)
# cv2.imshow('table2_red',table2_red)
# cv2.imshow('table2_blue',table2_blue)
# cv2.imshow('table3_red',table3_red)
# cv2.imshow('table3_blue',table3_blue)
# cv2.imshow('table4_red',table4_red)
# cv2.imshow('table4_blue',table4_blue)


#moniter=eightRegionsOcrClass.OCRAreaMonitor(MONITOR_REGIONS)

#index=moniter._process_frame(orginal)
#print(index)
MONITOR_REGIONS_QUART = [
    (215, 1280, 175, 50),  # table0
    (740, 1280, 175, 50),  # table1
    (215, 1850, 175, 50),  # table2
    (740, 1850, 175, 50),  # table3
    ]

table1=orginal[1280:1280+50,220:220+175]
cv2.imshow('table1',table1)
cv2.imwrite('./ocr_fial_file/test1.png',table1)
cv2.waitKey()

