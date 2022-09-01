import { StringNullable } from "vee-validate";

export interface ISignUp {
    email: string;
    name: string;
    password: string;
    company_name: string;
}

export interface IUserProfile {
    email: string;
    is_active: boolean;
    is_superuser: boolean;
    name: string;
    id: number;
}

export interface IUserProfileUpdate {
    email?: string;
    name?: string;
    password?: string;
    is_active?: boolean;
    is_superuser?: boolean;
}

export interface IUserProfileCreate {
    email: string;
    name?: string;
    password?: string;
    is_active?: boolean;
    is_superuser?: boolean;
}
