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
export interface CompanySdsIndexResponse {
  files: Array<CompanySdsIndexResponseUnit>;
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
  data: Array<any>;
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
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user?: CompanySdsIndexResponseUnitAssistantLogUser;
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

export interface CreateCompanySdsRequestBody {
  sdses: Array<File>;
  note: string;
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
  data: string;
}

export interface UpdateCompanySdsRequestBody {
  name: string;
  note: string;
  status_id: number;
  company_name: string;
  data: string;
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
  reproductive_toxicities: Array<string>;
  specific_target_organ_toxicity_single_exposures: Array<string>;
  specific_target_organ_toxicity_repeated_exposures: Array<string>;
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
  country: string | null;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  user_id: string;
  sds: CompanySdsAdminShowResponseSds;
  assistant_logs: Array<CompanySdsAdminShowResponseAssistantLog>;
  sds_section2_ghs: CompanySdsAdminShowResponseSdsSection2Ghs;
  sds_section2_ghs_reproductive_toxicities: Array<CompanySdsAdminShowResponseSdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposure: Array<CompanySdsAdminShowResponseSdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposure: Array<CompanySdsAdminShowResponseSdsSection2GhsToxicityRepeatedExposure>;
  timestamp: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  published_at: string;
  revised_at: string;
}

export interface CompanySdsAdminShowResponseSds {
  id: number;
  uuid: string;
  name: string;
  data: Array<any>;
  company_name: string;
  note: string;
  status_id: number;
  timestamp: number;
  updated_by: string;
  file_id: string;
  company_id: string;
  published_at: string | null;
  revised_at: string | null;
  sds_section2_ghs: CompanySdsAdminShowResponseSdsSection2Ghs;
  sds_section2_ghs_reproductive_toxicities: Array<CompanySdsAdminShowResponseSdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposure: Array<CompanySdsAdminShowResponseSdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposure: Array<CompanySdsAdminShowResponseSdsSection2GhsToxicityRepeatedExposure>;
  sds_products: Array<CompanySdsAdminShowResponseSdsProduct>;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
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
  sds_section1_manufacturer: Array<CompanySdsAdminShowResponseSdsSection1Manufacturer>;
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

export interface CompanySdsAdminIndexResponseUnit {
  id: number;
  uuid: string;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  user_id: string;
  assistant_logs: Array<CompanySdsAdminIndexResponseAssistantLog>;
  sds_section2_label: CompanySdsAdminIndexResponseUnitResponseSdsSection2Ghs;
  sds_section2_ghs_reproductive_toxicities: Array<CompanySdsAdminIndexResponseUnitSdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposure: Array<CompanySdsAdminIndexResponseUnitSdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposure: Array<CompanySdsAdminIndexResponseUnitSdsSection2GhsToxicityRepeatedExposure>;
  sds_products: Array<CompanySdsAdminIndexResponseUnitSdsProduct>;
  timestamp: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  published_at: string;
  revised_at: string;
}

export interface CompanySdsAdminIndexResponseUnitResponseSdsSection2Ghs {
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

export interface CompanySdsAdminIndexResponseUnitSdsSection2GhsReproductiveToxicity {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseUnitSdsSection2GhsToxicitySingleExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseUnitSdsSection2GhsToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseUnitSdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section3_list: Array<CompanySdsAdminIndexResponseUnitSdsSection3>;
  sds_section9_list: Array<CompanySdsAdminIndexResponseUnitSdsSection9>;
  sds_section1_importers: Array<CompanySdsAdminIndexResponseUnitSdsSection1Importer>;
  sds_section1_manufacturers: Array<CompanySdsAdminIndexResponseUnitSdsSection1Manufacturer>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseUnitSdsSection1Manufacturer {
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

export interface CompanySdsAdminIndexResponseUnitSdsSection1Importer {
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

export interface CompanySdsAdminIndexResponseUnitSdsSection3 {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  sds_id: string;
  sds_product_id: string;
  sds_section3_cas_list: Array<CompanySdsAdminIndexResponseUnitSdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseUnitSdsSection3Cas {
  id: number;
  cas_number: string;
  sds_id: string;
  sds_section3_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseUnitSdsSection9 {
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

export interface CompanySdsAdminIndexResponseSds {
  id: number;
  uuid: string;
  name: string;
  data: Array<any>;
  company_name: string;
  note: string;
  status_id: number;
  timestamp: number;
  updated_by: string;
  file_id: string;
  company_id: string;
  published_at: string | null;
  revised_at: string | null;
  sds_section2_ghs: CompanySdsAdminIndexResponseSdsSection2Ghs;
  sds_section2_ghs_reproductive_toxicities: Array<CompanySdsAdminIndexResponseSdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposure: Array<CompanySdsAdminIndexResponseSdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposure: Array<CompanySdsAdminIndexResponseSdsSection2GhsToxicityRepeatedExposure>;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
}

export interface CompanySdsAdminIndexResponseSdsSection2Ghs {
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

export interface CompanySdsAdminIndexResponseSdsSection2GhsReproductiveToxicity {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseSdsSection2GhsToxicitySingleExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseSdsSection2GhsToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseAssistantLog {
  id: number;
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user?: CompanySdsAdminIndexResponseAssistantLogUser;
}

export interface CompanySdsAdminIndexResponseSdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section3_list: Array<CompanySdsAdminIndexResponseSdsSection3>;
  sds_section9_list: Array<CompanySdsAdminIndexResponseSdsSection9>;
  sds_section1_manufacturer: Array<CompanySdsAdminIndexResponseSdsSection1Manufacturer>;
  sds_section1_importer: Array<CompanySdsAdminIndexResponseSdsSection1Importer>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseSdsSection1Manufacturer {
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

export interface CompanySdsAdminIndexResponseSdsSection1Importer {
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

export interface CompanySdsAdminIndexResponseSdsSection3 {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  sds_id: string;
  sds_product_id: string;
  sds_section3_cas_list: Array<CompanySdsAdminIndexResponseSdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseSdsSection3Cas {
  id: number;
  cas_number: string;
  sds_id: string;
  sds_section3_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsAdminIndexResponseSdsSection9 {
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

export interface CompanySdsAdminIndexResponseAssistantLogUser {
  uuid: string;
  name: string;
  email: string;
}
