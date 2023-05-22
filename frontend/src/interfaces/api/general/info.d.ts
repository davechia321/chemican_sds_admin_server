export interface InquiryRequestBody {
  email: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  company_name: string;
  department: string;
  position: string;
  phone: string;
}

export interface QuotationRequestBody {
  first_name: string;
  last_name: string;
  middle_name: string;
  company_name: string;
  email: string;
  phone: string;
  plan_id: number;
}
