import { StringNullable } from "vee-validate";

export interface UserIndexResponseUnit {
    email: string;
    is_active: boolean;
    is_superuser: boolean;
    name: string;
    company_id: string;
    id: number;
    created_at: Date | null;
    updated_at: Date | null;
    deleted_at: Date | null;
};

export interface UserShowResponse {
    id: number;
    name: string;
    email: string;
    company_id: string;
    is_active: boolean;
    is_superuser: boolean;
    created_at: Date | null;
    updated_at: Date | null;
    deleted_at: Date | null;
};

export interface UserUpdateRequestBody {
    id: number;
    name: string;
    email: string;
    company_id: string;
    is_active: boolean;
    is_superuser: boolean;
    created_at: Date | null;
    updated_at: Date | null;
    deleted_at: Date | null;
};

export interface UserUpdateResponse {
    id: number;
    name: string;
    email: string;
    company_id: string;
    is_active: boolean;
    is_superuser: boolean;
    created_at: Date | null;
    updated_at: Date | null;
    deleted_at: Date | null;
};

export interface UserCreateRequestBody {
    name: string;
    email: string;
    company_id: string;
    is_active: boolean;
    is_superuser: boolean;
};

export interface UserCreateResponse {
    id: number;
    name: string;
    email: string;
    company_id: string;
    is_active: boolean;
    is_superuser: boolean;
    created_at: Date | null;
    updated_at: Date | null;
    deleted_at: Date | null;
};
