#from paddleocr import TextRecognition

import threading
import datetime
import random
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
        # self.monitor = TextRecognition(model_name="PP-OCRv5_server_rec",
        #                                model_dir = const.BASE_DIR / "paddleOcr" / "official_models" / "PP-OCRv5_server_rec",
        #                                device='cpu',
        #                                use_tensorrt=False,
        #                                precision="fp16",
        #                                enable_mkldnn=False,
        #                                )



    def set_frame(self, frame):
        """设置新帧并激活监测"""
        with self.lock:
            self.current_frame = frame
            self.active = True



    def _process_region(self, frame, region):
        x, y, w, h = region
        roi = frame[y:y + h, x:x + w].copy()

        if roi.size == 0:
            print(f"空区域: {region}")
            return ""
        try:
            # 捕获predict()返回值的所有可能结构
            output = self.monitor.predict(input=roi, batch_size=1)
            # 情景1：标准输出 (rec_texts, rec_scores)
            if len(output) > 0:
                return output[0]['rec_text']
            else:
                return None

        except Exception as e:
            print(f"OCR识别异常: {e} | 输出类型: {type(output) if 'output' in locals() else 'N/A'}")
            return ""
        finally:
            del roi


    def _process_frame(self, frame):
        """处理当前帧的所有区域，比较指定分组并返回满足条件的组索引"""
        try:
            # # 初始化存储8个区域数字的列表
            # temp = []  # 默认值0防止后续计算错误
            # for i, region in enumerate(self.regions):
            #     # 识别当前区域的文本
            #     detected_text = self._process_region(frame, region)
            #     print(detected_text,datetime.datetime.now())
            #     if detected_text.isdigit():
            #         if int(detected_text)<50:
            #             temp.append(int(detected_text))
            #         else:
            #             temp.append(0)
            #     else:
            #         temp.append(0)
            #     # if temp[i] == 0:
            #     #     filename = f'{datetime.datetime.now().strftime("%Y%m%d_%H%M%S")}_{i}.png'
            #     #     cv2.imwrite(filename, roi)
            # if temp[0] - temp[1] > 5:
            #     return 0
            # elif temp[2] - temp[3] > 5:  # 区域3 vs 区域4
            #     return 1
            # elif temp[4] - temp[5] > 5:  # 区域5 vs 区域6
            #     return 2
            # elif temp[6] - temp[7] > 5:  # 区域7 vs 区域8
            #     return 3
            return random.randint(0, 3)
            # else:
            #     return None
        except Exception as e:
            print(f'处理帧时出错: {e}')
            return None
        finally:
            del temp











