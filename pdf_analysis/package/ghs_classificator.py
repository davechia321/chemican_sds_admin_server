#!/usr/bin/env python
# coding: utf-8

# In[34]:


import csv
import re


# In[35]:


class GhsClassificator:

        def detect_hazard(input_text):
            detected_hazard = ''
            with open("package/ghs_classification.csv", "r", encoding="utf-8") as csv_file:
                ghs_dict = csv.DictReader(csv_file, delimiter=",", doublequote=True, lineterminator="\r\n", quotechar='"', skipinitialspace=True)
                for ghs in ghs_dict:
                    pattern_text = f'{ghs["日本語名"]}|{ghs["危険有害性"]}|{ghs["危険有害性のゆらぎ"]}' 
                    pattern = re.compile(pattern_text)
                    if bool(pattern.search(input_text)):
                        detected_hazard = ghs["日本語名"]
            return detected_hazard
        
        def detect_hazard_category(input_text, hazard):
            detected_category = ''
            with open("package/ghs_classification.csv", "r", encoding="utf-8") as csv_file:
                ghs_dict = csv.DictReader(csv_file, delimiter=",", doublequote=True, lineterminator="\r\n", quotechar='"', skipinitialspace=True)
                for ghs in ghs_dict:
                    pattern_text = f'{ghs["危険有害性区分"]}|{ghs["危険有害性区分のゆらぎ"]}' 
                    pattern = re.compile(pattern_text)
                    if (bool(pattern.search(input_text))) and (hazard == ghs["日本語名"]):
                        detected_category = ghs["危険有害性区分"]
            return detected_category


# In[29]:


#ghs_classificator = GhsClassificator
#detected_hazard = ghs_classificator.detect_hazard('可燃性・引火性エアゾール')
#ghs_classificator.detect_hazard_category('区分1', detected_hazard)


# In[ ]:




