export interface Sds {
  id: number;
  uuid: string;
  name: string;
  note: string;
  status_id: number;
  timestamp: number;
  updated_by: string;
  company_id: string;
  published_at: string | null;
  revised_at: string | null;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
  sds_section8_list: Array<SdsSection8>;
  sds_section14: {
    id: number;
    sds_id: string;
    un_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
  sds_products: Array<SdsProduct>;
  sds_type: {
    id: number;
    sds_id: string;
    language_id: number;
    is_embedded: boolean;
    fee: number;
    comment: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
}

export interface SdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section1_manufacturers: Array<SdsSection1Manufacturer>;
  sds_section1_importers: Array<SdsSection1Manufacturer>;
  sds_section2_ghs: SdsSection2Ghs;
  sds_section2_label: SdsSection2Label;
  sds_section2_ghs_reproductive_toxicities: Array<SdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposures: Array<SdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposures: Array<SdsSection2GhsToxicityRepeatedExposure>;
  sds_section3: SdsSection3;
  sds_section8_acgih_list: Array<SdsSection8ACGIH>;
  sds_section8_jsoh_list: Array<SdsSection8JSOH>;
  sds_section8_dnel_dmel_list: Array<SdsSection8DNELDMEL>;
  sds_section9_list: Array<SdsSection9>;
  sds_section15_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    law: string;
    regulation1: string;
    regulation2: string;
    regulation3: string;
    regulation4: string;
    regulation5: string;
    applicable: boolean;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section15_id: number;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section15_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection1Importer {
  id: number;
  sds_id: string;
  sds_product_id: number;
  name: string;
  address: string;
  phone: string;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection1Manufacturer {
  id: number;
  sds_id: string;
  sds_product_id: number;
  name: string;
  address: string;
  phone: string;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2Ghs {
  id: number;
  sds_id: string;
  sds_product_id: number;
  explosives: string;
  flammable_gases: string;
  aerosols: string;
  oxidizing_gases: string;
  gases_under_pressure: string;
  flammable_liquids: string;
  flammable_solids: string;
  self_reactive: string;
  pyrophoric_liquids: string;
  pyrophoric_solids: string;
  self_heating: string;
  substances_and_mixtures: string;
  oxidizing_liquids: string;
  oxidizing_solids: string;
  organic_peroxides: string;
  corrosive_to_metals: string;
  desensitized_explosives: string;
  acute_toxicity_oral: string;
  acute_toxicity_dermal: string;
  acute_toxicity_inhalation_gases: string;
  acute_toxicity_inhalation_vapours: string;
  acute_toxicity_inhalation_dusts: string;
  acute_toxicity_inhalation_mists: string;
  skin_corrosion_irritation: string;
  serious_eye_damage_irritation: string;
  respiratory_sensitization: string;
  skin_sensitization: string;
  germ_cell_mutagenicity: string;
  carcinogenicity: string;
  aspiration_hazard: string;
  hazardous_to_the_aquatic_environment_acute: string;
  hazardous_to_the_aquatic_environment_long_term: string;
  hazardous_to_the_ozone_layer: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2Label {
  id: number;
  sds_id: string;
  sds_product_id: number;
  bomb: boolean;
  fire: boolean;
  fire_circle: boolean;
  gas: boolean;
  toxic: boolean;
  corrosion: boolean;
  exclamation: boolean;
  health: boolean;
  environment: boolean;
  signal_words: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2GhsReproductiveToxicity {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2GhsToxicitySingleExposure {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2GhsToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  composition: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<SdsSection3Material>;
}

export interface SdsSection3Material {
  id: number;
  sds_id: string;
  sds_section3_id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  concentration_inequarity_sign_min: string;
  concentration_inequarity_sign_max: string;
  concentration_min: number;
  concentration_max: number;
  concentration_unit: string;
  cas_list: Array<SdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3Cas {
  id: number;
  sds_id: string;
  sds_section3_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8 {
  id: number;
  sds_id: string;
  skin_protection: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8ACGIH {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category: string;
  concentration: number | null;
  concentration_unit: string;
  concentration_note: string;
  amount: number | null;
  amount_unit: string;
  amount_note: string;
  other: string;
  material_list: Array<SdsSection8ACGIHMaterial>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8ACGIHMaterial {
  id: number;
  sds_id: string;
  sds_section8_acgih_id: number;
  material_name: string;
  cas_list: Array<SdsSection8ACGIHCas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8ACGIHCas {
  id: number;
  sds_id: string;
  sds_section8_acgih_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8JSOH {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category_dust: string;
  category_dust_respirable: string;
  category_concentration: string;
  concentration: number | null;
  concentration_unit: string;
  concentration_note: string;
  amount: number | null;
  amount_unit: string;
  amount_note: string;
  other: string;
  material_list: Array<SdsSection8JSOHMaterial>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8JSOHMaterial {
  id: number;
  sds_id: string;
  sds_section8_jsoh_id: number;
  material_name: string;
  cas_list: Array<SdsSection8JSOHCas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8JSOHCas {
  id: number;
  sds_id: string;
  sds_section8_jsoh_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8DNELDMEL {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category_user: string;
  category_term: string;
  category_dust_route: string;
  category_measurement: string;
  concentration: number | null;
  concentration_unit: string;
  concentration_note: string;
  amount: number | null;
  amount_unit: string;
  amount_note: string;
  other: string;
  material_list: Array<SdsSection8DNELDMELMaterial>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8DNELDMELMaterial {
  id: number;
  sds_id: string;
  sds_section8_dnel_dmel_id: number;
  material_name: string;
  cas_list: Array<SdsSection8DNELDMELCas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection8DNELDMELCas {
  id: number;
  sds_id: string;
  sds_section8_dnel_dmel_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection9 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  condition: string;
  form: string;
  physical_condition: string;
  flash_point: string;
  measurement_method: string;
  flash_point_list: Array<SdsSection9FlashPoint>;
  boiling_point_list: Array<SdsSection9BoilingPoint>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection9FlashPoint {
  id: number;
  sds_id: string;
  sds_section9_id: number;
  flash_point_min: number;
  flash_point_max: number;
  flash_point_inequarity_sign_min: string;
  flash_point_inequarity_sign_max: string;
  flash_point_unit: string;
  flash_point: string;
  measurement_method: string;
  note: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection9BoilingPoint {
  id: number;
  sds_id: string;
  sds_section9_id: number;
  boiling_point_min: number;
  boiling_point_max: number;
  boiling_point_inequarity_sign_min: string;
  boiling_point_inequarity_sign_max: string;
  boiling_point_unit: string;
  boiling_point: string;
  measurement_method: string;
  note: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection15 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  law: string;
  regulation1: string;
  regulation2: string;
  regulation3: string;
  regulation4: string;
  regulation5: string;
  applicable: boolean;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<SdsSection15Material>;
}

export interface SdsSection15Material {
  id: number;
  sds_id: string;
  sds_section15_id: number;
  material_name: string;
  cas_list: Array<SdsSection15Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection15Cas {
  id: number;
  sds_id: string;
  sds_section15_material_id: number;
  cas_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}
