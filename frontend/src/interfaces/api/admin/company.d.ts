export interface CompanySdsIndexResponseUnit {
  id: number;
  uuid: string;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  sds_products: Array<CompanySdsIndexResponseUnitSdsProduct>;
  timestamp: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  published_at: string;
  revised_at: string;
}

export interface CompanySdsIndexResponseUnitSds {
  uuid: string;
  assistant_logs: Array<CompanySdsIndexResponseUnitAssistantLog>;
  company_id: string;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
}

export interface CompanySdsIndexResponseUnitAssistantLog {
  id: number;
  sds_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user: CompanySdsIndexResponseUnitAssistantLogUser;
}

export interface CompanySdsIndexResponseUnitSdsProduct {
  id: number;
  name: string;
  sds_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsIndexResponseUnitAssistantLogUser {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
}

export interface CompanySdsDataResponse {
  data: string;
}

export interface CreateCompanySdsRequestUnit {
  sds_uuid: string;
  filename: string;
  upload_filename: string;
  timestamp: number;
  gcs_signed_url: string | null;
  note: string | null;
}

export interface CreateCompanySdsRequestBody {
  sdses: Array<CreateCompanySdsRequestUnit>;
}

export interface CompanySdsCountResponse {
  total: number;
}

export interface UpdateAdminSdsRequestBody {
  file: File;
  status_id: number;
  assistant_log_id: number;
}

export interface SdsAdminShowResponse {
  sds: SdsAdminShowResponseSds;
}

export interface SdsAdminShowResponseSds {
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
  sds_section8_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    skin_protection: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section14: SdsAdminShowResponseSdsSection14;
  assistant_logs: Array<{
    id: number;
    sds_id: string;
    user_id: string;
    started_at: string | null;
    ended_at: string | null;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    user: {
      uuid: string;
      first_name: string;
      last_name: string;
      middle_name: string;
      email: string;
    };
  }>;
  sds_products: Array<SdsAdminShowResponseSdsProduct>;
  assistant_log_cannot_analysis: Array<AssistantLogCannotAnalysis>;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
}

export interface AssistantLogCannotAnalysis {
  id: number;
  user_id: string;
  created_at: string;
  sds_id: string;
  comment: string;
}

export interface SdsAdminShowResponseAssistantLog {
  id: number;
  sds_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user?: SdsAdminShowResponseAssistantLogUser;
}

export interface SdsAdminShowResponseAssistantLogUser {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
}

export interface SdsAdminShowResponseSdsSection2Label {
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

export interface SdsAdminShowResponseSdsSection2GhsReproductiveToxicity {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsAdminShowResponseSdsSection2GhsToxicitySingleExposure {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsAdminShowResponseSdsSection2GhsToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  sds_product_id: number;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsAdminShowResponseSdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section2_ghs: {
    id: number;
    sds_id: string;
    sds_product_id: number;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    oxidizing_gases: string;
    substances_and_mixtures: string;
    acute_toxicity_dermal: string;
    respiratory_sensitization: string;
    gases_under_pressure: string;
    oxidizing_liquids: string;
    acute_toxicity_inhalation_gases: string;
    skin_sensitization: string;
    flammable_liquids: string;
    oxidizing_solids: string;
    acute_toxicity_inhalation_vapours: string;
    germ_cell_mutagenicity: string;
    flammable_solids: string;
    organic_peroxides: string;
    acute_toxicity_inhalation_dusts: string;
    carcinogenicity: string;
    explosives: string;
    self_reactive: string;
    corrosive_to_metals: string;
    acute_toxicity_inhalation_mists: string;
    aspiration_hazard: string;
    flammable_gases: string;
    pyrophoric_liquids: string;
    desensitized_explosives: string;
    hazardous_to_the_aquatic_environment_acute: string;
    hazardous_to_the_aquatic_environment_long_term: string;
    aerosols: string;
    pyrophoric_solids: string;
    acute_toxicity_oral: string;
    skin_corrosion_irritation: string;
    hazardous_to_the_ozone_layer: string;
    self_heating: string;
    serious_eye_damage_irritation: string;
  };
  sds_section2_label: SdsAdminShowResponseSdsSection2Label;
  sds_section2_ghs_reproductive_toxicities: Array<SdsAdminShowResponseSdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposures: Array<SdsAdminShowResponseSdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposures: Array<SdsAdminShowResponseSdsSection2GhsToxicityRepeatedExposure>;
  sds_section3_list: Array<SdsAdminShowResponseSdsSection3>;
  sds_section9_list: Array<SdsAdminShowResponseSdsSection9>;
  sds_section1_importers: Array<SdsAdminShowResponseSdsSection1Importer>;
  sds_section1_manufacturers: Array<SdsAdminShowResponseSdsSection1Manufacturer>;
  sds_section8_acgih_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category: string;
    ppm: number;
    amount: number;
    other: string;
    concentration_unit: string;
    amount_unit: string;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_acgih_id: number;
      material_name: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_acgih_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_jsoh_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category_concentration: string;
    category_dust: string;
    category_dust_respirable: string;
    ppm: number;
    amount: number;
    other: string;
    concentration_unit: string;
    amount_unit: string;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_jsoh_id: number;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_jsoh_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_dnel_dmel_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category_user: string;
    category_term: string;
    category_dust_route: string;
    category_measurement: string;
    ppm: number;
    amount: number;
    other: string;
    concentration_unit: string;
    amount_unit: string;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_dnel_dmel_id: number;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_dnel_dmel_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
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

export interface SdsAdminShowResponseSdsSection1Manufacturer {
  id: number;
  name: string;
  address: string;
  phone: string;
  sds_id: string;
  sds_product_id: number;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsAdminShowResponseSdsSection1Importer {
  id: number;
  name: string;
  address: string;
  phone: string;
  sds_id: string;
  sds_product_id: number;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsAdminShowResponseSdsSection3 {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  concentration_inequarity_sign_min: string;
  concentration_inequarity_sign_max: string;
  concentration_unit: string;
  concentration_min: number | null;
  concentration_max: number | null;
  sds_id: string;
  sds_product_id: number;
  sds_section3_cas_list: Array<SdsAdminShowResponseSdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsAdminShowResponseSdsSection3Cas {
  id: number;
  cas_number: string;
  sds_id: string;
  sds_section3_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsAdminShowResponseSdsSection9 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  condition: string;
  flash_point: string;
  physical_condition: string;
  form: string;
  measurement_method: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsAdminShowResponseSdsSection14 {
  id: number;
  sds_id: string;
  un_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseAssistantLogUser {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
}

export interface AdminGetCompaniesResponseUnit {
  uuid: string;
  name: string;
  phone: string;
  customer_id: string;
  subscription_id: string;
  plan_id: number;
  next_paid_at: string | null;
  renewed_at: string | null;
  subscribed_at: string | null;
  created_at: string | null;
  updated_at: string | null;
  deleted_at: string | null;
}

export interface AdminCreateCompanyRequestBody {
  email: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  password: string;
  company_name: string;
  plan_id: number;
  department: string;
  position: string;
  phone: string;
}

export interface AdminCreateCompanyResponse {
  email: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  password: string;
  company_name: string;
}
