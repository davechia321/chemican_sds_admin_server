export interface UserIndexResponseUnit {
  email: string;
  is_active: boolean;
  is_superuser: boolean;
  name: string;
  company_id: string;
  uuid: string;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface UserShowResponse {
  uuid: string;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  is_superuser: boolean;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface UserUpdateRequestBody {
  uuid: string;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  is_superuser: boolean;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface UserUpdateResponse {
  uuid: string;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  is_superuser: boolean;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

export interface UserCreateRequestBody {
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  is_superuser: boolean;
}

export interface UserCreateResponse {
  uuid: string;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  is_superuser: boolean;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}
