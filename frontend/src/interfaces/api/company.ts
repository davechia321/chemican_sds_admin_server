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
export interface CompanyFileSingleResponse {
  file: CompanyFileIndexResponseUnit;
}
export interface CompanyFileIndexResponse {
  files: Array<CompanyFileIndexResponseUnit>;
}
export interface CompanyFileIndexResponseUnit {
  id: number;
  uuid: string;
  country: string | null;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  user_id: string;
  sds: CompanyFileIndexResponseUnitSds;
  timestamp: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  published_at: string;
  revised_at: string;
}

export interface CompanyFileIndexResponseUnitSds {
  uuid: string;
  data: Array<any>;
  assistant_logs: Array<CompanyFileIndexResponseUnitAssistantLog>;
  company_name: string;
  file_id: string;
  company_id: string;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
}

export interface CompanyFileIndexResponseUnitAssistantLog {
  id: number;
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user?: CompanyFileIndexResponseUnitAssistantLogUser;
}

export interface CompanyFileIndexResponseUnitAssistantLogUser {
  uuid: string;
  name: string;
  email: string;
}

export interface CompanyFileDataResponse {
  data: string;
}

export interface CreateCompanyFileRequestBody {
  files: Array<File>;
  note: string;
}

export interface CompanyFileCountResponse {
  total: number;
}

export interface DeleteCompanyFilesRequestBody {
  file_uuid_list: Array<string>;
}

export interface UpdateCompanyFileSdsRequestBody {
  uuid: string;
  company_id: string;
  company_name: string;
  product_name: string;
  file_id: string;
  data: string;
}

export interface UpdateCompanyFileRequestBody {
  name: string;
  note: string;
  status_id: number;
  company_name: string;
  data: string;
  published_at: string | null;
  revised_at: string | null;
}

export interface UpdateAdminCompanyFileRequestBody {
  file: File;
  status_id: number;
  assistant_log_id: number;
}

export interface CompanyFileAdminShowResponse {
  file: CompanyFileAdminShowResponseFile;
}

export interface CompanyFileAdminShowResponseFile {
  id: number;
  uuid: string;
  country: string | null;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  user_id: string;
  sds: CompanyFileAdminShowResponseSds;
  assistant_logs: Array<CompanyFileAdminShowResponseAssistantLog>;
  timestamp: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  published_at: string;
  revised_at: string;
}

export interface CompanyFileAdminShowResponseSds {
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

export interface CompanyFileAdminShowResponseAssistantLog {
  id: number;
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user?: CompanyFileAdminShowResponseAssistantLogUser;
}

export interface CompanyFileAdminShowResponseAssistantLogUser {
  uuid: string;
  name: string;
  email: string;
}

export interface CompanyFileAdminIndexResponseUnit {
  id: number;
  uuid: string;
  country: string | null;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  user_id: string;
  sds: CompanyFileIndexResponseUnitSds;
  assistant_logs: Array<CompanyFileAdminIndexResponseAssistantLog>;
  timestamp: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  published_at: string;
  revised_at: string;
}

export interface CompanyFileAdminIndexResponseSds {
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

export interface CompanyFileAdminIndexResponseAssistantLog {
  id: number;
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user?: CompanyFileAdminIndexResponseAssistantLogUser;
}

export interface CompanyFileAdminIndexResponseAssistantLogUser {
  uuid: string;
  name: string;
  email: string;
}
