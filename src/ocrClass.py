from PySide6.QtCore import QThread, Signal, QMutex, QMutexLocker
import cv2,pytesseract
pytesseract.pytesseract.tesseract_cmd = r'E:\Tesseract-OCR\tesseract.exe'
lang = "eng"
config = r'--psm 7 -c tessedit_char_whitelist=0123456789,.'

class OCRThread(QThread):
    result_signal = Signal(str)

    def __init__(self):
        super().__init__()
        self.current_frame = None
        self.mutex = QMutex()  # 保护共享数据的锁
        self.running = False  # 退出标志

    def set_ocr_frame(self, frame):
        # 加锁写入帧数据
        with QMutexLocker(self.mutex):
            self.current_frame = frame
            print('OCR_FRAME设置成功')


    def run(self):
        self.running = True
        print('OCR线程启动')
        while self.running:
            # 加锁读取帧数据
            with QMutexLocker(self.mutex):
                frame = self.current_frame
                # 清空避免重复处理
                self.current_frame = None

            if frame is not None:
                try:
                    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
                    ret,bin_gray=cv2.threshold(gray,200,255,cv2.THRESH_BINARY)
                    text = pytesseract.image_to_string(
                        bin_gray, lang=lang, config=config
                    )


                    self.result_signal.emit(text.strip())
                    print(text)
                except Exception as e:
                    print(f"OCR Error: {str(e)}")
            if frame is None:
                #print('Orc线程休眠')
                self.msleep(500)  # 降低CPU占用

    def safe_stop(self):
        self.running = False
        print('中止OCR线程')
        self.wait()  # 等待线程完全退出  