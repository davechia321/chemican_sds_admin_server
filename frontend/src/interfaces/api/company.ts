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
}

export interface UpdateAdminCompanySdsRequestBody {
  file: File;
  status_id: number;
  assistant_log_id: number;
}

export interface CompanySdsAdminShowResponse {
  file: CompanySdsAdminShowResponseSds;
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

export interface CompanySdsAdminIndexResponseUnit {
  id: number;
  uuid: string;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  user_id: string;
  assistant_logs: Array<CompanySdsAdminIndexResponseAssistantLog>;
  timestamp: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  published_at: string;
  revised_at: string;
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
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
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

export interface CompanySdsAdminIndexResponseAssistantLogUser {
  uuid: string;
  name: string;
  email: string;
}
