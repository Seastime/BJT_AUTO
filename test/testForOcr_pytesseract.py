import pytesseract
import eightRegionsOcrClass
pytesseract.pytesseract.tesseract_cmd = r'E:\Tesseract-OCR\tesseract.exe'
lang = "eng"
config = r'--psm 7 -c tessedit_char_whitelist=0123456789,.'
MONITOR_REGIONS = [
        (1280,1340,225,400),  # 区域1
        (1280,1340,745,920),  # 区域2
        (1850,1910,225,400),  # 区域3
        (1850,1910,745,920)  # 区域4
    ]
ocrthread=eightRegionsOcrClass.OCRAreaMonitor(
        regions=MONITOR_REGIONS,
        )
