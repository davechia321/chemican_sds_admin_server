#!/usr/bin/env python
# coding: utf-8

# In[1]:


# ライブラリ設定
import fitz


# In[ ]:


class PdfImageExtractor:
    
    def extract_images(filename):
        # PDFファイルを読み込む
        doc = fitz.open(filename)
 
        # 画像情報を格納するリストを作成
        images = []
 
        #１ページずつ画像データを取得
        for page in range(len(doc)):
            images.append(doc[page].get_images())
 
        # ページ内の画像情報を順番に処理
        pixmaps = []
        exts = []
        for image in images:
            pix_array = []
            ext_array = []
            # ページ内の画像情報を処理する
            if (image != []):
                for i in range(len(image)):
                    # 画像情報の取得
                    xref = image[i][0]
                    smask = image[i][1]
                    if image[i][8] == 'FlateDecode':
                        ext_array.append('png')
                    elif image[i][8] == 'DCTDecode':
                        ext_array.append('jpeg')
                    else:
                        continue
                    # マスク情報の取得と画像の再構築
                    pix = fitz.Pixmap(doc.extract_image(xref)["image"])
                    if smask > 0:
                        mask = fitz.Pixmap(doc.extract_image(smask)["image"])
                        pix = fitz.Pixmap(pix, 0) 
                        pix = fitz.Pixmap(pix, mask)
                    pix_array.append(pix)
            pixmaps.append(pix_array)
            exts.append(ext_array)
        return images, pixmaps, exts


# In[ ]:




