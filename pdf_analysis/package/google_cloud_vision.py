#!/usr/bin/env python
# coding: utf-8

# In[19]:


import io
import json
import os

import cld3
import pdf2image
from google.cloud import vision
from google.oauth2 import service_account

# In[20]:pip 


class GoogleCloudVision:
    
    def __init__(self):
        # 身元証明書のjson読み込み
        service_account_file = os.environ["GOOGLE_CLOUD_VISION_SERVICE_ACCOUNT"]
        self.credentials = service_account.Credentials.from_service_account_file('package/cloud_vision.json')#from_service_account_info(json.loads(service_account_file))
        self.client = vision.ImageAnnotatorClient(credentials=self.credentials)
        
    def text_detection(self, content):
        image = vision.Image(content=content)
        # TEXT_DETECTIONは比較的短い文字列に適しており、単語や単語の境界を取得できる
        response = self.client.text_detection(image=image)
        detected_text = ''
        for text in response.text_annotations:
            detected_text += text.description
        return detected_text
                  
    def document_text_detection(self, content):
        image = vision.Image(content=content)
        # OCRで文章を取得したいならDOCUMENT_TEXT_DETECTION
        response = self.client.document_text_detection(image=image)
        return response.full_text_annotation.text
    
    def detect_language(self, filepath):
        #Pdfを画像に変換
        pdf_images = pdf2image.convert_from_path(filepath, dpi=200, fmt='jpg')
        all_text = ''
        #画像をOCR解析
        for pageNo, pdf_image in enumerate(pdf_images):
            buf = io.BytesIO()
            pdf_image.save(buf, format='JPEG')
            byte_im = buf.getvalue()
            all_text += self.document_text_detection(byte_im)
        #言語判定
        return cld3.get_language(all_text)[0]