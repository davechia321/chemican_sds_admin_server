export interface InquiryRequestBody {
  user_name: string;
  company_name: string;
  email: string;
  phone: string;
}

export interface QuotationRequestBody {
  user_name: string;
  company_name: string;
  email: string;
  phone: string;
  plan_id: number;
}
