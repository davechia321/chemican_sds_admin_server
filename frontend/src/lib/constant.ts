export const MAX_FILE_SIZE = 10 * 1024 * 1024;

export const LABEL_DICT = {
  '0_Product_name': '製品名称',
  '1_Manufacturer_Supplier_name': '製造者または輸入者の名称',
  '2_Manufacturer_Supplier_address': '製造者または輸入者の住所',
  '3_Manufacturer_Supplier_phone_number': '製造者または輸入者の電話番号',
  '8_GHS_label_image': 'GHSラベル',
  '9_Chemical_name': '化学物質名',
  '10_CSCL_number': '化審法番号',
  '11_CAS_number': 'CAS番号',
  '12_Content_percentage': '含有割合',
  '19_Appearance_or_Physical_condition': '外観',
  '20_Flash_point': '引火点',
  '21_UN_number': 'UN番号',
  '22_Update_date': '作成日または更新日',
  '23_Physical_condition': '物理的状態',
  '24_Form': '形状',
  '25_measurement_method': '引火点(計測方式)',
  '26_Manufacturer_Supplier_email': '',
  '27_Explosives': '爆発物',
  '28_Flammable gases （including chemically unstable gases）': '可燃性ガス',
  '29_Aerosols': 'エアゾール',
  '30_Oxidizing gases': '酸化性ガス',
  '31_Gases under pressure': '高圧ガス',
  '32_Flammable liquids': '引火性液体',
  '33_Flammable solids': '可燃性固体',
  '34_Self-reactive substances and mixtures': '自己反応性化学品',
  '35_Pyrophoric liquids': '自然発火性液体',
  '36_Pyrophoric solids': '自然発火性固体',
  '37_Self-heating substances and mixtures': '自己発熱性化学品',
  '38_Substances and mixtures which, in contact with water, emit flamm':
    '水反応可燃性化学品',
  '39_Oxidizing liquids': '酸化性液体',
  '40_Oxidizing solids': '酸化性固体',
  '41_Organic peroxides': '有機過酸化物',
  '42_Corrosive to metals': '金属腐食性化学品',
  '43_Desensitized explosives': '鈍性化爆発物',
  '44_Acute toxicity （Oral）': '急性毒性（経口）',
  '45_Acute toxicity （Dermal）': '急性毒性（経皮）',
  '46_Acute toxicity （Inhalation: Gases）': '急性毒性（吸入：ガス）',
  '47_Acute toxicity （Inhalation: Vapours）': '急性毒性（吸入：蒸気）',
  '48_Acute toxicity （Inhalation: Dusts and mists）':
    '急性毒性（吸入：粉塵、ミスト）',
  '49_Skin corrosion/irritation': '皮膚腐食性／刺激性',
  '50_Serious eye damage/eye irritation': '眼に対する重篤な損傷性／眼刺激性',
  '51_Respiratory sensitization': '呼吸器感作性',
  '52_Skin sensitization': '皮膚感作性',
  '53_Germ cell mutagenicity': '生殖細胞変異原性',
  '54_Carcinogenicity': '発がん性',
  '55_Reproductive toxicity': '生殖毒性',
  '56_Specific target organ toxicity - Single exposure':
    '特定標的臓器毒性（単回暴露）',
  '57_Specific target organ toxicity - Repeated exposure':
    '特定標的臓器毒性（反復暴露）',
  '58_Aspiration hazard': '誤えん有害性',
  '59_Hazardous to the aquatic environment （Acute）':
    '水生環境有害性　短期（急性）',
  '60_Hazardous to the aquatic environment （Long-term）':
    '水生環境有害性　長期（慢性）',
  '61_Hazardous to the ozone layer': 'オゾン層への有害性',
};

export const SYMBOL_REGEX = /[!-\/:-@\[-`{-~¥\.]/g;
