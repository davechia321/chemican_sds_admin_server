export interface AdminCreateUserRequestBody {
  name: string;
  email: string;
  company_id: string;
  role_id: number;
}

export interface AdminCreateUserResponse {
  uuid: string;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface AdminUpdateUserRequestBody {
  name: string;
  email: string;
  company_id: string;
  role_id: number;
}

export interface AdminUpdateUserResponse {
  uuid: string;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface AdminDeleteUserResponse {
  uuid: string;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string;
}

export interface AdminGetUsers {
  total: number;
  users: Array<{
    uuid: string;
    name: string;
    email: string;
    company_id: string;
    role_id: number;
    company: {
      uuid: string;
      name: string;
    };
  }>;
}
