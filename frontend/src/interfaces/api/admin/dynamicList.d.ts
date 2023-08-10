export interface AdminCreateDynamicListRequestBody {
  name: string;
  description: string;
  company_id: string;
  created_by: string;
  query: string;
}

export interface AdminCreateDynamicListResponse {
  id: number;
  name: string;
  description: string;
  company_id: string;
  created_by: string;
  query: string;
  company: {
    name: string;
  };
}

export interface AdminUpdateDynamicListRequestBody {
  id: number;
  name: string;
  description: string;
  company_id: string;
  created_by: string;
  query: string;
}

export interface AdminUpdateDynamicListResponse {
  id: number;
  name: string;
  description: string;
  company_id: string;
  created_by: string;
  query: string;
  company: {
    name: string;
  };
}

export interface AdminDeleteDynamicListResponse {
  id: number;
  name: string;
  description: string;
  company_id: string;
  created_by: string;
  query: string;
  company: {
    name: string;
  };
}

export interface AdminGetDynamicLists {
  total: number;
  dynamic_lists: Array<{
    id: number;
    name: string;
    description: string;
    company_id: string;
    created_by: string;
    query: string;
    company: {
      name: string;
    };
  }>;
}
