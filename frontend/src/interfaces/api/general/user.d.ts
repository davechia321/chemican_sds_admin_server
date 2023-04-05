import { StringLiteral } from 'typescript';

export interface UserIndexResponseUnit {
  email: string;
  is_active: boolean;
  first_name: string;
  last_name: string;
  middle_name: string;
  phone: string;
  department: string;
  position: string;
  company_id: string;
  uuid: string;
  role_id: number;
  created_at: Date | null;
  updated_at: Date | null;
  deleted_at: Date | null;
}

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

export interface UserCreateRequestBody {
  first_name: string;
  last_name: string;
  middle_name: string;
  email: string;
  phone: string;
  department: string;
  position: string;
  company_id: string;
  is_active: boolean;
}

export interface UserCreateResponse {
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
