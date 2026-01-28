from paddleocr import TextRecognition
import cv2
import threading
import time
from PIL import Image
import datetime
import re

import const


class OCRAreaMonitor:
    def __init__(self, regions):
        """
        初始化OCR区域监测器

        参数：
        regions - 监测区域列表，格式[(x1, y1, w1, h1), ...]
        target_digits - 目标数字列表，如[1, 2, 3]
        tesseract_path - Tesseract可执行文件路径
        """
        self.regions = regions
        self.active = False
        self.lock = threading.Lock()
        self.current_frame = None
        self.event = threading.Event()
        self.monitor=TextRecognition(model_name="PP-OCRv5_server_rec",
                                    model_dir=r'E:\PYCHARM\PythonProject7\paddleOcr\official_models\PP-OCRv5_server_rec',
                                    device='cpu',
                                    use_tensorrt=False,
                                    precision="fp16",
                                    enable_mkldnn=False,
                        )



        # 启动监测线程
        # self.monitor_thread = threading.Thread(target=self._monitor_loop, daemon=True)
        # self.monitor_thread.start()

    def set_frame(self, frame):
        """设置新帧并激活监测"""
        with self.lock:
            self.current_frame = frame
            self.active = True
        self.event.set()  # 唤醒监测线程

    def _monitor_loop(self):
        """监测线程主循环"""
        while True:
            print('wait')
            self.event.wait()  # 休眠直到新帧到达

            frame = None
            with self.lock:
                if self.active and self.current_frame is not None:
                    frame = self.current_frame
                    self.active = False  # 单次激活模式
                    #self.current_frame=None

            if frame is not None:
                result = self._process_frame(frame)
                if result:
                    print(f"检测到TABLE,区域坐标: {result}")
                else:
                    print('None')
            time.sleep(0.1)  # 降低CPU占用

    def _preprocess_region(self, region_img):
        """图像预处理：灰度化+二值化+降噪"""
        # 灰度化
        gray = cv2.cvtColor(region_img, cv2.COLOR_BGR2GRAY)
        # Otsu自适应二值化
        _, binary = cv2.threshold(gray,50,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
        # 中值滤波降噪
        denoised = cv2.medianBlur(binary, 3)
        return region_img

    def _process_region(self, frame, region):
        x, y, w, h = region
        roi = frame[y:y + h, x:x + w]

        if roi.size == 0:
            print(f"空区域: {region}")
            return ""

        processed = self._preprocess_region(roi)
        cv2.imwrite(f"debug_region_{x}_{y}.png", processed)  # 保存预处理图像用于调试

        try:
            # 捕获predict()返回值的所有可能结构


            output = self.monitor.predict(input=roi, batch_size=1)
            # 情景1：标准输出 (rec_texts, rec_scores)
            if len(output)>0:
                return output[0]['rec_text']
            else:
                return None
        except Exception as e:
            print(f"OCR识别异常: {e} | 输出类型: {type(output) if 'output' in locals() else 'N/A'}")
            return ""
    # def _process_region(self, frame, region):
    #     x, y, w, h = region
    #     roi = frame[y:y + h, x:x + w]
    #
    #     if roi.size == 0:  # 空区域检查
    #         return ""
    #
    #     processed = self._preprocess_region(roi)
    #
    #     try:
    #         # 正确解析PP-OCRv5输出结构：元组 (rec_texts, rec_scores)
    #         rec_texts, rec_scores = self.monitor.predict(input=processed, batch_size=1)
    #
    #         # 显式检查识别结果是否非空
    #         if rec_texts:  # 等价于 len(rec_texts) > 0
    #             return rec_texts[0]  # 返回第一个识别文本
    #         else:
    #             print(f"OCR未识别到文本: 区域{region}")
    #             return ""  # 返回空字符串避免后续解析崩溃
    #     except Exception as e:
    #         print(f"OCR识别异常: {e}")
    #         return ""  # 异常时返回空字符串

    def _process_frame(self, frame):
        """处理当前帧的所有区域，比较指定分组并返回满足条件的组索引"""
        try:
            # 初始化存储8个区域数字的列表
            temp = []   # 默认值0防止后续计算错误

            for i, region in enumerate(self.regions):
                # 识别当前区域的文本
                detected_text = self._process_region(frame, region)
                red,blue=extract_two_integers(detected_text)
                temp.append(red)
                temp.append(blue)
                x,y,w,h=region
                roi=frame[y:y + h, x:x + w]
                if temp[i] == 0:
                    filename = f'{datetime.datetime.now().strftime("%Y%m%d_%H%M%S")}_{i}.png'
                    cv2.imwrite(filename,roi)
            if   temp[0] - temp[1] > 5:
                return 0
            elif temp[2] - temp[3] > 5:  # 区域3 vs 区域4
                return 1
            elif temp[4] - temp[5] > 5:  # 区域5 vs 区域6
                return 2
            elif temp[6] - temp[7] > 5:  # 区域7 vs 区域8
                return 3
            else:
                return None
        except Exception as e:
            print(f'处理帧时出错: {e}')
            return None

def extract_two_integers(input_str):
    """从字符串中提取两个整数变量，自动清理特殊符号"""
    # 清理字符串：保留数字和空格（分隔符）[1,6,8](@ref)
    #cleaned_str = re.sub(r'[^\d\s]', '', input_str)  # 删除非数字/空格字符
    s_cleaned = re.sub(r'[^0-9]', ' ', input_str)
    # 分割字符串并过滤空值[2,3](@ref)
    print(input_str)
    parts = [s for s in s_cleaned.split() if s.strip()]
    print(parts)
    # 提取两个整数（带异常处理）
    if len(parts) < 2:
        raise ValueError(f"提取失败：字符串需包含至少两个有效数字（清理后：'{s_cleaned}'）")

    try:
        a = int(parts[0])
        b = int(parts[1])
        return a, b
    except ValueError as e:
        raise ValueError(f"转换失败：{e}") from None


ocr=OCRAreaMonitor(const.MONITOR_REGIONS_QUART)
img=cv2.imread('./renoOrgin/tablelist.jpg')
output2=ocr.monitor.predict(input=img,batch_size=1)
print(output2)







