export interface AdminCreateUserRequestBody {
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  company_id: string;
  role_id: number;
  phone: string;
  position: string;
  department: string;
  password: string;
}

export interface AdminCreateUserResponse {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  phone: string;
  position: string;
  department: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface AdminUpdateUserRequestBody {
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  company_id: string;
  role_id: number;
  phone: string;
  position: string;
  department: string;
}

export interface AdminUpdateUserResponse {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  phone: string;
  position: string;
  department: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface AdminDeleteUserResponse {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  phone: string;
  position: string;
  department: string;
  created_at: string;
  updated_at: string;
  deleted_at: string;
}

export interface AdminGetUsers {
  total: number;
  users: Array<{
    uuid: string;
    first_name: string;
    last_name: string;
    middle_name: string;
    email: string;
    company_id: string;
    role_id: number;
    phone: string;
    position: string;
    department: string;
    is_active: boolean;
    company: {
      uuid: string;
      name: string;
    };
  }>;
}
