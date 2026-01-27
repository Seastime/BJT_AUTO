from paddleocr import TextRecognition
import os
import cv2
import const
import re




model = TextRecognition(model_name="PP-OCRv5_server_rec",
                        model_dir=const.BASE_DIR / "paddleOcr" / "official_models" / "PP-OCRv5_server_rec",
                        device='cpu',
                        use_tensorrt=False,
                        precision="fp16",
                        enable_mkldnn=False,
                        )
img=cv2.imread('./ocr_fial_file/0.png')
output = model.predict(input=img, batch_size=1)
print(len(output))
inputstr=output[0]['rec_text']






# 示例用法





