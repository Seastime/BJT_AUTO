import cv2
import numpy
import pytesseract
from paddle.base.libpaddle.eager.ops.legacy import frame

pytesseract.pytesseract.tesseract_cmd = r'E:\Tesseract-OCR\tesseract.exe'
lang = "eng"
config = r'--psm 7 -c tessedit_char_whitelist=0123456789'
cap=cv2.VideoCapture('jypic/jygame.mp4')
fps=cap.get(cv2.CAP_PROP_FPS)

#img=cv2.imread('./cash.png')
#corpped=img[0:80,:]
#corpped=img
#gray_3s=cv2.cvtColor(corpped,cv2.COLOR_BGR2GRAY)
#ret3s,binary3s=cv2.threshold(gray_3s,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
while True:
    frame=cv2.imread('./renoOrgin/total_tableList_real.jpg')
    w,h=175,60
    table1=frame[1280:1340,225:400]
    table2=frame[1280:1340,745:920]
    table3=frame[1850:1910,225:400]
    table4=frame[1850:1910,745:920]
    temp=frame[500:,:]
    gray=cv2.cvtColor(table3,cv2.COLOR_BGR2GRAY)
    ret2,binary1=cv2.threshold(gray,50,255,cv2.THRESH_BINARY)
    gray2 = cv2.cvtColor(table4, cv2.COLOR_BGR2GRAY)
    _, binary2 = cv2.threshold(gray2, 50, 255, cv2.THRESH_BINARY)
    #cv2.imshow('frame',temp)
    cv2.imshow('img',table3)
    cv2.imshow('img2', table4)
    cv2.imshow('bin1',binary1)
    cv2.imshow('bin2', binary2)

    text1 = pytesseract.image_to_string(binary1,lang, config)
    text2 = pytesseract.image_to_string(binary2, lang, config)
    print(text1)
    print(text2)
    numbers = [int(x) for x in text1.split() if x]
    a, b = numbers  # 解包为两个变量
    print(a, b)  # 输出：22 20
    cv2.waitKey()



