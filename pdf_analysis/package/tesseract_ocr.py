#!/usr/bin/env python
# coding: utf-8

# In[3]:


# ライブラリ設定
import os
from PIL import Image, ImageDraw, ImageFont
import pyocr
import pyocr.builders
import numpy as np
import cv2
import cld3
import pdf2image


# In[1]:


class TesseractOcr:
        
    # Pillow -> OpenCV
    def pil2cv(self, image):
        new_image = np.array(image, dtype=np.uint8)
        if new_image.ndim == 2:  # モノクロ
            pass
        elif new_image.shape[2] == 3:  # カラー
            new_image = cv2.cvtColor(new_image, cv2.COLOR_RGB2BGR)
        elif new_image.shape[2] == 4:  # 透過
            new_image = cv2.cvtColor(new_image, cv2.COLOR_RGBA2BGRA)
        return new_image
    
    # OpenCV -> Pillow
    def cv2pil(self, image):
        new_image = image.copy()
        if new_image.ndim == 2:  # モノクロ
            pass
        elif new_image.shape[2] == 3:  # カラー
            new_image = cv2.cvtColor(new_image, cv2.COLOR_BGR2RGB)
        elif new_image.shape[2] == 4:  # 透過
            new_image = cv2.cvtColor(new_image, cv2.COLOR_BGRA2RGBA)
        new_image = Image.fromarray(new_image)
        return new_image

    def save_text_boxes_img(self, filepath, boxes, resized, output):
        for index, box in enumerate(boxes):
            font_size = 48
            font = ImageFont.truetype('ヒラギノ丸ゴ ProN W4.ttc', font_size)
            draw = ImageDraw.Draw(resized)
            draw.rectangle([(box.position[0][0], box.position[0][1]), (box.position[1][0], box.position[1][1])], outline=(0, 255, 0), width=2)
            draw.text((box.position[0][0], box.position[0][1] - font_size), f'{index}. ' + box.content, (255, 0, 0), font)
        resized.save(output)
        
    def get_processed_img(self, img_org, scale=2):
        # 画像の読み込み
        #img_org = Image.open(filepath)
        img_rgb = img_org.convert("RGB")
        pixels = img_rgb.load()
        
        # 画像加工（黒っぽい色以外は白=255,255,255にする）
        c_max = 169
        for j in range(img_rgb.size[1]):
            for i in range(img_rgb.size[0]):
                if (pixels[i, j][0] > c_max or pixels[i, j][1] > c_max or pixels[i, j][0] > c_max):
                    pixels[i, j] = (255, 255, 255)
        # OpenCV画像に変換
        cv_image = self.pil2cv(img_rgb)
        cv_resized = cv2.resize(cv_image, (cv_image.shape[1]*scale, cv_image.shape[0]*scale), interpolation=cv2.INTER_CUBIC)
        resized = self.cv2pil(cv_resized)
        return resized
    
    def extract_text(self, img_org):
        # OCRエンジンの取得
        tools = pyocr.get_available_tools()
        tool = tools[0]
        tesseract_layout = 6
        builder = pyocr.builders.TextBuilder(tesseract_layout = tesseract_layout)
        processed_image = self.get_processed_img(img_org)
        # OCR実行
        boxes = tool.image_to_string(processed_image, lang='eng+jpn', builder=pyocr.builders.WordBoxBuilder(tesseract_layout = tesseract_layout))
        #self.save_text_boxes_img(filepath, boxes, processed_image, filepath.split('.')[0] + '_detect.jpg')
        return boxes
    
    def merge_text_boxes(self, text_boxes, char_margin = 100, line_margin = 80):
        merged_text_boxes = []
        for new_text_box in text_boxes:
            new_line = True
            for merged_text_box in merged_text_boxes:
                # 同じ文か判断
                if ((abs(merged_text_box.position[0][1] - new_text_box.position[0][1]) < line_margin) and 
                        (abs(merged_text_box.position[1][0] - new_text_box.position[0][0]) < char_margin)):
                    # 同じ文なら文字列連結
                    merged_text_box.content = merged_text_box.content + new_text_box.content
                    # 右上の座標アップデート(タプルがアップデート出来ないため、positionごと入れ替え
                    updated_box_position = ((merged_text_box.position[0][0], merged_text_box.position[0][1]), (new_text_box.position[1][0], new_text_box.position[1][1]))
                    merged_text_box.position = updated_box_position
                    new_line = False
            # 違う行なら新たに挿入
            if new_line:
                merged_text_boxes.append(new_text_box)
        
        return merged_text_boxes
    
    def detect_language(self, filepath):
        pdf_images = pdf2image.convert_from_path(filepath, dpi=200, fmt='jpg')
        all_text = ''
        for pageNo, pdf_image in enumerate(pdf_images):
            for box in self.extract_text(pdf_image):
                all_text += box.content
        #1000文字以下の検出の場合はOCR解析できなかったとみなす
        if len(all_text) > 1000:
            return cld3.get_language(all_text)[0]
        else:
            return 'OCR 解析不可'
        
    def classify_ghs(self, filepath):
        boxes = self.extract_text(filepath)
        merged_text_boxes = self.merge_text_boxes(boxes)
        self.save_text_boxes_img(filepath, merged_text_boxes, self.get_processed_img(filepath), filepath.split('.')[0] + '_detect_merge.jpg')
        return merged_text_boxes


# In[5]:


#tesseract_ocr = TesseractOcr()
#tesseract_ocr.classify_ghs('pg0_img0.jpeg')


# In[ ]:




