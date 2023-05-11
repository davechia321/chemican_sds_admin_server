export interface UserShowResponse {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  department: string;
  position: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface UserUpdateRequestBody {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  department: string;
  position: string;
  company_id: string;
  is_active: boolean;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface UserUpdateResponse {
  uuid: string;
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  department: string;
  position: string;
  company_id: string;
  is_active: boolean;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}
