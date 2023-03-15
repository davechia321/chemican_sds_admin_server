export interface CompanyShowResponse {
  uuid: string;
  name: string;
  phone: string;
  customer_id: string;
  subscription_id: string;
  plan_id: number;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanyUserResponseUnit {
  email: string;
  is_active: boolean;
  role_id: number;
  name: string;
  company_id: string;
  id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanyUpdateRequestParams {
  companyId: string;
}

export interface CompanyUpdateRequestBody {
  name: string;
  phone: string;
}

export interface CompanyUpdateResponse {
  uuid: string;
  name: string;
  phone: string;
  customer_id: string;
  subscription_id: string;
  plan_id: number;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanyDeleteResponse {
  uuid: string;
  name: string;
  phone: string;
  customer_id: string;
  subscription_id: string;
  plan_id: number;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface CompanyUserCreateRequestBody {
  name: string;
  email: string;
}

export interface CompanyUserCreateResponse {
  id: number;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface ISessionCreate {
  customer_id: string;
  price_id: string;
}

export interface CompanySubscriptionScheduleCreateRequestBody {
  plan_id: number;
  customer_id: string;
  company_id: string;
  coupon_code: string;
}

export interface CompanySubscriptionScheduleUpdateRequestBody {
  plan_id: number;
}

export interface CreateBillingPortalSessionRequestBody {
  url: string;
}
export interface CompanySdsSingleResponse {
  file: CompanySdsIndexResponseUnit;
}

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
  company_name: string;
  file_id: string;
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
  name: string;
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

export interface DeleteCompanySdsesRequestBody {
  sds_uuid_list: Array<string>;
}

export interface UpdateCompanySdsSdsRequestBody {
  uuid: string;
  company_id: string;
  company_name: string;
  product_name: string;
  file_id: string;
}

export interface UpdateCompanySdsRequestBody {
  name: string;
  note: string;
  status_id: number;
  company_name: string;
  published_at: string | null;
  revised_at: string | null;
  bomb: boolean;
  fire: boolean;
  fire_circle: boolean;
  gas: boolean;
  corrosion: boolean;
  toxic: boolean;
  exclamation: boolean;
  health: boolean;
  environment: boolean;
  signal_words: string;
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
  un_number: string;
  reproductive_toxicities: Array<string>;
  specific_target_organ_toxicity_single_exposures: Array<string>;
  specific_target_organ_toxicity_repeated_exposures: Array<string>;
  sds_section8_list: Array<string>;
  products: Array<{
    name: string;
    sds_section3_list: Array<{
      material_name: string;
      concentration: string;
      encs_number: string;
      ishl_number: string;
      sds_section3_cas_list: Array<{
        cas_number: string;
      }>;
    }>;
    sds_section8_acgih_list: Array<{
      category: string;
      ppm: string;
      amount: string;
      other: string;
      material_name: string;
      cas_number: string;
    }>;
    sds_section8_jsoh_list: Array<{
      category_concentration: string;
      category_dust: string;
      category_dust_respirable: string;
      ppm: string;
      amount: string;
      other: string;
      material_name: string;
      cas_number: string;
    }>;
    sds_section8_dnel_dmel_list: Array<{
      category_user: string;
      category_term: string;
      category_dust_route: string;
      category_measurement: string;
      ppm: string;
      amount: string;
      other: string;
      material_name: string;
      cas_number: string;
    }>;
    sds_section9_list: Array<{
      condition: string;
      flash_point: string;
      physical_condition: string;
      form: string;
      measurement_method: string;
    }>;
    importers: Array<{
      name: string;
      phone: string;
      address: string;
    }>;
    manufacturers: Array<{
      name: string;
      phone: string;
      address: string;
    }>;
  }>;
}

export interface UpdateAdminCompanySdsRequestBody {
  file: File;
  status_id: number;
  assistant_log_id: number;
}

export interface CompanySdsAdminShowResponse {
  sds: CompanySdsAdminShowResponseSds;
}

export interface CompanySdsAdminShowResponseSds {
  id: number;
  uuid: string;
  name: string;
  company_name: string;
  note: string;
  status_id: number;
  timestamp: number;
  updated_by: string;
  file_id: string;
  company_id: string;
  published_at: string | null;
  revised_at: string | null;
  sds_section2_label: CompanySdsAdminShowResponseSdsSection2Label;
  sds_section2_ghs: {
    id: number;
    sds_id: string;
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
  sds_section2_ghs_reproductive_toxicities: Array<CompanySdsAdminShowResponseSdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposures: Array<CompanySdsAdminShowResponseSdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposures: Array<CompanySdsAdminShowResponseSdsSection2GhsToxicityRepeatedExposure>;
  sds_section8_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: string;
    skin_protection: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section14: CompanySdsAdminShowResponseSdsSection14;
  assistant_logs: Array<{
    id: number;
    file_id: string;
    user_id: string;
    started_at: string | null;
    ended_at: string | null;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    user: {
      uuid: string;
      name: string;
      email: string;
    };
  }>;
  sds_products: Array<CompanySdsAdminShowResponseSdsProduct>;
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

export interface CompanySdsAdminShowResponseAssistantLog {
  id: number;
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user?: CompanySdsAdminShowResponseAssistantLogUser;
}

export interface CompanySdsAdminShowResponseAssistantLogUser {
  uuid: string;
  name: string;
  email: string;
}

export interface CompanySdsAdminShowResponseSdsSection2Label {
  id: number;
  sds_id: string;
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

export interface CompanySdsAdminShowResponseSdsSection2Ghs {
  id: number;
  sds_id: string;
  bomb: boolean;
  fire: boolean;
  fire_circle: boolean;
  gas: boolean;
  toxic: boolean;
  corrosion: boolean;
  exclamation: boolean;
  health: boolean;
  environment: boolean;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection2GhsReproductiveToxicity {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection2GhsToxicitySingleExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection2GhsToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section3_list: Array<CompanySdsAdminShowResponseSdsSection3>;
  sds_section9_list: Array<CompanySdsAdminShowResponseSdsSection9>;
  sds_section1_importers: Array<CompanySdsAdminShowResponseSdsSection1Importer>;
  sds_section1_manufacturers: Array<CompanySdsAdminShowResponseSdsSection1Manufacturer>;
  sds_section8_acgih_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: string;
    category: string;
    ppm: string;
    amount: string;
    other: string;
    material_name: string;
    cas_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_jsoh_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: string;
    category_concentration: string;
    category_dust: string;
    category_dust_respirable: string;
    ppm: string;
    amount: string;
    other: string;
    material_name: string;
    cas_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_dnel_dmel_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: string;
    category_user: string;
    category_term: string;
    category_dust_route: string;
    category_measurement: string;
    ppm: string;
    amount: string;
    other: string;
    material_name: string;
    cas_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection1Manufacturer {
  id: number;
  name: string;
  address: string;
  phone: string;
  sds_id: string;
  sds_product_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection1Importer {
  id: number;
  name: string;
  address: string;
  phone: string;
  sds_id: string;
  sds_product_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection3 {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  sds_id: string;
  sds_product_id: string;
  sds_section3_cas_list: Array<CompanySdsAdminShowResponseSdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection3Cas {
  id: number;
  cas_number: string;
  sds_id: string;
  sds_section3_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection9 {
  id: number;
  sds_id: string;
  sds_product_id: string;
  condition: string;
  flash_point: string;
  physical_condition: string;
  form: string;
  measurement_method: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminShowResponseSdsSection14 {
  id: number;
  sds_id: string;
  un_number: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseAssistantLogUser {
  uuid: string;
  name: string;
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

export interface CompanySdsShowResponse {
  sds: {
    id: number;
    uuid: string;
    name: string;
    company_name: string;
    note: string;
    status_id: number;
    timestamp: number;
    updated_by: string;
    file_id: string;
    company_id: string;
    published_at: string | null;
    revised_at: string | null;
    sds_section2_ghs: {
      id: number;
      sds_id: string;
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
    };
    sds_section2_ghs_reproductive_toxicities: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_single_exposure: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_repeated_exposure: Array<{
      id: number;
      sds_id: string;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section8_list: Array<{
      id: number;
      sds_id: string;
      skin_protection: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section14: {
      id: number;
      sds_id: string;
      un_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    };
    sds_products: Array<{
      id: number;
      name: string;
      sds_id: string;
      sds_section3_list: Array<{
        id: number;
        material_name: string;
        concentration: string;
        encs_number: string;
        ishl_number: string;
        sds_id: string;
        sds_product_id: string;
        sds_section3_cas_list: Array<{
          id: number;
          cas_number: string;
          sds_id: string;
          sds_section3_id: string;
          created_at: string;
          updated_at: string;
          deleted_at: string | null;
        }>;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section8_acgih_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: string;
        category: string;
        ppm: string;
        amount: string;
        other: string;
        material_name: string;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section8_jsoh_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: string;
        category_concentration: string;
        category_dust: string;
        category_dust_respirable: string;
        ppm: string;
        amount: string;
        other: string;
        material_name: string;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section8_dnel_dmel_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: string;
        category_user: string;
        category_term: string;
        category_dust_route: string;
        category_measurement: string;
        ppm: string;
        amount: string;
        other: string;
        material_name: string;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section9_list: Array<{
        id: number;
        sds_id: string;
        sds_product_id: string;
        condition: string;
        flash_point: string;
        physical_condition: string;
        form: string;
        measurement_method: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_importers: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        sds_id: string;
        sds_product_id: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      sds_section1_manufacturer: Array<{
        id: number;
        name: string;
        address: string;
        phone: string;
        sds_id: string;
        sds_product_id: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    deleted_at: string | null;
    updated_at: string;
    assistant_logs: Array<{
      id: number;
      file_id: string;
      user_id: string;
      started_at: string | null;
      ended_at: string | null;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      user: {
        uuid: string;
        name: string;
        email: string;
      };
    }>;
  };
}

export interface AdminCreateCompanyRequestBody {
  email: string;
  name: string;
  password: string;
  company_name: string;
  plan_id: number;
}

export interface AdminCreateCompanyResponse {
  email: string;
  name: string;
  password: string;
  company_name: string;
}
