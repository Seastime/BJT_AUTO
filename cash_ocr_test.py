from ocrClass import OCRThread
import numpy as np
import cv2
import pytesseract
pytesseract.pytesseract.tesseract_cmd = r'E:\Tesseract-OCR\tesseract.exe'
lang = "eng"
config = r'--psm 7 -c tessedit_char_whitelist=0123456789,.'
cashx,cashy,cashw,cashh=250,280,150,40
frame_view=np.zeros((2376, 1080, 3),np.uint8) #初始化空图片
orginal_view=cv2.imread('./doc/renoOrgin/cash_test.jpg')
frame_view=orginal_view.copy()
cash_img=frame_view[cashy:cashy+cashh,cashx:cashx+cashw]
#cv2.imwrite('./doc/renoOrgin/cash_test.jpg',orginal_view)
gray = cv2.cvtColor(cash_img, cv2.COLOR_BGR2GRAY)
ret,bin_gray=cv2.threshold(gray,200,255,cv2.THRESH_BINARY)
text = pytesseract.image_to_string(
                        bin_gray, lang=lang, config=config
                    )
print(text)
cv2.imshow('frame_view',orginal_view)
cv2.imshow('cash_img',cash_img)
cv2.waitKey()
