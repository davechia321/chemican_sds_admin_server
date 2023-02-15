#!/usr/bin/env python
# coding: utf-8

# In[2]:


from pdfminer.converter import PDFPageAggregator
from pdfminer.layout import LAParams, LTContainer, LTTextBox, LTTextLine, LTChar
from pdfminer.pdfinterp import PDFPageInterpreter, PDFResourceManager
from pdfminer.pdfpage import PDFPage
from pdfrw import PdfReader
from pdfrw.buildxobj import pagexobj
from pdfrw.toreportlab import makerl
from reportlab.pdfgen import canvas
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase import pdfmetrics
from reportlab.lib.units import mm
import fitz
import itertools
from package.ghs_classificator import GhsClassificator
import json
import cld3


# In[6]:


class PdfTextExtractor:

    def __init__(self, line_overlap, word_margin, char_margin, line_margin, detect_vertical):
        self.laparams = LAParams(line_overlap=line_overlap,
                            word_margin=word_margin,
                            char_margin=char_margin,
                            line_margin=line_margin,
                            detect_vertical=detect_vertical)
        self.resource_manager = PDFResourceManager()
        self.device = PDFPageAggregator(self.resource_manager, laparams=self.laparams)
        self.interpreter = PDFPageInterpreter(self.resource_manager, self.device)
    
    def find_textboxes(self, layout_obj):
        if isinstance(layout_obj, LTTextBox):
            return [layout_obj]
        if isinstance(layout_obj, LTContainer):
            boxes = []
            for child in layout_obj:
                boxes.extend(self.find_textboxes(child))
            return boxes
        return []
    
    def find_textlines(self, layout_obj):
        if isinstance(layout_obj, LTTextLine):
            return [layout_obj]
        if isinstance(layout_obj, LTTextBox):
            lines = []
            for child in layout_obj:
                lines.extend(self.find_textlines(child))
            return lines
        return []
    
    def find_characters(self, layout_obj):
        if isinstance(layout_obj, LTChar):
            return [layout_obj]
        if isinstance(layout_obj, LTTextLine):
            characters = []
            for child in layout_obj:
                characters.extend(self.find_characters(child))
            return characters
        return []
    
    def save_text_boxes_pdf(self, in_path, text_boxes, out_path):
        # 保存先PDFデータを作成
        cc = canvas.Canvas(out_path)
        # PDFを読み込む
        pdf = PdfReader(in_path, decompress=False)
        # box number
        box_number = 0
        # PDFのページデータを取得
        for pageNo, page in enumerate(pdf.pages):
            # ページデータをXobjへの変換
            pp = pagexobj(page)
            # ReportLabオブジェクトへの変換 
            rl_obj = makerl(cc, pp)
            # 展開
            cc.doForm(rl_obj)
            for text_box in text_boxes[pageNo]:
                # 長方形の描画
                cc.setStrokeColorRGB(0, 1, 0)
                cc.rect(text_box.bbox[0], text_box.bbox[1], text_box.bbox[2] - text_box.bbox[0], text_box.bbox[3] - text_box.bbox[1], fill=0)
                # 日本語の描画
                cc.setFillColorRGB(1, 0, 0)
                font_name = "HeiseiKakuGo-W5"
                pdfmetrics.registerFont(UnicodeCIDFont(font_name))
                cc.setFont(font_name, 10)
                cc.drawString(text_box.bbox[0], text_box.bbox[3], f'<{box_number}> {text_box.get_text()}')
                box_number += 1
            # ページデータの確定
            cc.showPage()
        # PDFの保存
        cc.save()
        
    def save_text_boxes_fitz_pdf(self, in_path, text_boxes, out_path):
        # 既存PDFの読み取り
        reader = fitz.open(in_path)
        # 新規PDFの作成
        writer = fitz.open()
        # box number
        box_number = 0
        for pageNo in range(len(reader)):
            # 既存PDFを新規PDFに流し込む
            writer.insert_pdf(reader, from_page=pageNo, to_page=pageNo)
            # 既存PDFを読み込む
            page = writer.load_page(pageNo)
            for text_box in text_boxes[pageNo]:
                # テキスト挿入
                page.insert_text(fitz.Point(text_box.bbox[0], page.mediabox.height - text_box.bbox[3]),  # top-left of 1st char
                                f'{box_number}. {text_box.get_text()}',  # the text (honors '\n')
                                fontname="japan",  # the default font
                                fontsize=8,  # the default font size
                                rotate=0,  # also available: 90, 180, 270
                                color=(1, 0, 0))
                box_number += 1
                # 矩形挿入
                page.draw_rect(fitz.Rect(fitz.Point(text_box.bbox[0], page.mediabox.height - text_box.bbox[3]), fitz.Point(text_box.bbox[2], page.mediabox.height - text_box.bbox[1])), color=(0.0, 1.0, 0.0), width=1)
        # 保存
        writer.save(out_path)
    
    def save_ghs_detection_pdf(self, in_path, ghs_classification, out_path):
        # 既存PDFの読み取り
        reader = fitz.open(in_path)
        # 新規PDFの作成
        writer = fitz.open()
        for pageNo in range(len(reader)):
            # 既存PDFを新規PDFに流し込む
            writer.insert_pdf(reader, from_page=pageNo, to_page=pageNo)
            # 既存PDFを読み込む
            page = writer.load_page(pageNo)
            for ghs in ghs_classification[pageNo]:
                fontsize = 8;
                # 検出テキスト挿入
                page.insert_text(fitz.Point(ghs["hazard_bbox"][0], page.mediabox.height - ghs["hazard_bbox"][3]),  # top-left of 1st char
                                f'{ghs["hazard_text"]}',  # the text (honors '\n')
                                fontname="japan",  # the default font
                                fontsize=fontsize,  # the default font size
                                rotate=0,  # also available: 90, 180, 270
                                color=(1, 0, 0))
                # 危険有害性テキスト挿入
                page.insert_text(fitz.Point(ghs["hazard_bbox"][0] + fontsize*len(ghs["hazard_text"]) + 1, page.mediabox.height - ghs["hazard_bbox"][3]),  # top-left of 1st char
                                f'{ghs["hazard"]}',  # the text (honors '\n')
                                fontname="japan",  # the default font
                                fontsize=fontsize,  # the default font size
                                rotate=0,  # also available: 90, 180, 270
                                color=(0, 0, 1))
                # 矩形挿入
                page.draw_rect(fitz.Rect(fitz.Point(ghs["hazard_bbox"][0], page.mediabox.height - ghs["hazard_bbox"][3]), fitz.Point(ghs["hazard_bbox"][2], page.mediabox.height - ghs["hazard_bbox"][1])), color=(0.0, 1.0, 0.0), width=1)
                if "hazard_category" in ghs:
                    # 検出テキスト挿入
                    page.insert_text(fitz.Point(ghs["hazard_category_bbox"][0], page.mediabox.height - ghs["hazard_category_bbox"][3]),  # top-left of 1st char
                                    f'{ghs["hazard_category_text"]}',  # the text (honors '\n')
                                    fontname="japan",  # the default font
                                    fontsize=fontsize,  # the default font size
                                    rotate=0,  # also available: 90, 180, 270
                                    color=(1, 0, 0))
                    # 危険有害性区分テキスト挿入
                    page.insert_text(fitz.Point(ghs["hazard_category_bbox"][0] + fontsize*len(ghs["hazard_category_text"]) + 1, page.mediabox.height - ghs["hazard_category_bbox"][3]),  # top-left of 1st char
                                    f'{ghs["hazard_category"]}',  # the text (honors '\n')
                                    fontname="japan",  # the default font
                                    fontsize=fontsize,  # the default font size
                                    rotate=0,  # also available: 90, 180, 270
                                    color=(0, 0, 1))
                    # 矩形挿入
                    page.draw_rect(fitz.Rect(fitz.Point(ghs["hazard_category_bbox"][0], page.mediabox.height - ghs["hazard_category_bbox"][3]), fitz.Point(ghs["hazard_category_bbox"][2], page.mediabox.height - ghs["hazard_category_bbox"][1])), color=(0.0, 1.0, 0.0), width=1)
        # 保存
        writer.save(out_path)
        
    def sort_text_boxes(self, page, text_boxes, option='from_topleft_to_bottomright', y_margin = 10):
        sorted_text_boxes = []
        sort_by_x = lambda box: box.bbox[0]
        if option == 'from_topleft_to_bottomright':
            for new_text_box in text_boxes:
                new_line = True
                for current_text_box_line in sorted_text_boxes:
                    for current_text_box in current_text_box_line:
                        # 同じ行か判断
                        if abs(current_text_box.bbox[1] - new_text_box.bbox[1]) < y_margin:
                            new_line = False
                            break
                    # 同じ行なら要素を追加してX座標でソート
                    if not new_line:
                        current_text_box_line.append(new_text_box)
                        current_text_box_line.sort(key=sort_by_x)
                        break
                # 違う行なら新たに挿入
                if new_line:
                    sorted_text_boxes.append([new_text_box])
        
        return sorted_text_boxes
        
    def extract_text_boxes(self, filepath, text_boxes_pdf_filepath=None):
        text_boxes = []
        text_boxes_lines = []
        with open(filepath, 'rb') as f:
            for page in PDFPage.get_pages(f, check_extractable=False):
                # ページを処理する。
                self.interpreter.process_page(page)
                # LTPageオブジェクトを取得。
                layout = self.device.get_result()
                # 左上から右下の順番に並べ替え
                sorted_text_boxes = self.sort_text_boxes(page,self.find_textboxes(layout))
                text_boxes_lines.append(sorted_text_boxes)
                # 配列を平坦化
                flattened_text_boxes = list(itertools.chain.from_iterable(sorted_text_boxes))
                text_boxes.append(flattened_text_boxes)
        # text boxをpdfに描画して保存
        if (text_boxes_pdf_filepath is not None) & (text_boxes != []):
            try:
                #self.save_text_boxes_pdf(filepath, text_boxes, text_boxes_pdf_filepath)
                self.save_text_boxes_fitz_pdf(filepath, text_boxes, text_boxes_pdf_filepath)
            except Exception as e:
                print("Couldn't save text_boxes_pdf")
                print(e)
                import traceback
                traceback.print_exc()
        return text_boxes_lines
    
    def detect_language(self, filepath):
        all_text = ''
        with open(filepath, 'rb') as f:
            for page in PDFPage.get_pages(f, check_extractable=False):
                # ページを処理する。
                self.interpreter.process_page(page)
                # LTPageオブジェクトを取得。
                layout = self.device.get_result()
                # 左上から右下の順番に並べ替え
                for box in self.find_textboxes(layout):
                    all_text += box.get_text().strip()
        #検出されたテキストが1000字以下の場合は読み取り不可とみなす
        if len(all_text) > 1000: 
            return cld3.get_language(all_text)[0]
        else:
            return None
        
    def clasify_ghs(self, filepath, text_boxes_pdf_filepath=None, ghs_detection_pdf_filepath=None):
        text_boxes_lines = self.extract_text_boxes(filepath, text_boxes_pdf_filepath)
        ghs_classificator = GhsClassificator
        ghs_classification = []
        ghs_classification_pages = []
        for pageNo, text_boxes_lines_per_page in enumerate(text_boxes_lines):
            detected_hazard_list_per_page = []
            for lineNo, text_boxes_per_line in enumerate(text_boxes_lines_per_page):
                detected_hazard_list = []
                # 危険有害性の記述があるかスキャン
                for text_box in text_boxes_per_line:
                    detected_hazard = ghs_classificator.detect_hazard(text_box.get_text().replace(' ', ''))
                    if detected_hazard:
                        detected_hazard_dict = {"page":pageNo, "section": 2, "hazard_text":text_box.get_text().replace(' ', ''), "hazard_bbox":text_box.bbox, "hazard":detected_hazard}
                        detected_hazard_list.append(detected_hazard_dict)
                # 危険有害性の区分を検出
                if detected_hazard_list != []:
                    for detected_hazard_dict in detected_hazard_list:
                        for text_box in text_boxes_per_line:
                            # 区分の表記は有害性の区分よりも左側にある前提
                            if text_box.bbox[0] >= detected_hazard_dict["hazard_bbox"][0]:
                                hazard_category = ghs_classificator.detect_hazard_category(text_box.get_text().replace(' ', ''), detected_hazard_dict["hazard"])
                                if hazard_category:
                                    detected_hazard_dict["hazard_category_text"] = text_box.get_text().replace(' ', '')
                                    detected_hazard_dict["hazard_category_bbox"] = text_box.bbox
                                    detected_hazard_dict["hazard_category"] = hazard_category           
                    # 検出された危険有害性を追加
                    ghs_classification.extend(detected_hazard_list)
                    detected_hazard_list_per_page.extend(detected_hazard_list)
            #1ページごとに検出されたGHSを追加
            ghs_classification_pages.append(detected_hazard_list_per_page)
        # 検出されたGHSをpdfに描画
        if ghs_detection_pdf_filepath:
            self.save_ghs_detection_pdf(filepath, ghs_classification_pages, ghs_detection_pdf_filepath)
        return ghs_classification


# In[87]:


#pdf_text_extractor = PdfTextExtractor(line_overlap=0.5, word_margin=0.1, char_margin=2, line_margin=0.2, detect_vertical=False)
#output_json = pdf_text_extractor.clasify_ghs('sample.pdf', 'sample-detect.pdf', 'sample-ghs-detection.pdf')
#with open('output.json', 'w') as f:
#    json.dump(output_json, f, ensure_ascii=False, indent=4)


# In[ ]:




