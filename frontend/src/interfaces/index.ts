import { StringNullable } from "vee-validate";

export interface ISignUp {
    email: string;
    name: string;
    password: string;
    company_name: string;
}

export interface ICompany {
    uuid: string;
    name: string;
    customer_id: string;
    subscription_id: string;
    next_paid_at?: Date;
    plan_id: number;
    renewed_at?: Date;
}

export interface IUserProfile {
    email: string;
    is_active: boolean;
    is_superuser: boolean;
    name: string;
    company_id: string;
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

export interface IPaymentMethodData {
    id: string;
    object: string;
    billing_details: {
        address: {
            city: string | null;
            country: string | null;
            line1: string | null;
            line2: string | null;
            postal_code: string | null;
            state: string | null;
        },
        email: string | null;
        name: string | null;
        phone: string | null;
    },
    card: {
        brand: string;
        checks: {
            address_line1_check: string | null;
            address_postal_code_check?: string | null;
            cvc_check: string | null;
        },
        country: string;
        exp_month: number;
        exp_year: number;
        fingerprint: string;
        funding: string;
        generated_from: string | null;
        last4: string;
        networks: {
            available: Array<string>,
            preferred: string | null,
        },
        three_d_secure_usage: {
            supported: boolean
        },
        wallet: string | null;
    },
    created: number;
    customer: string;
    livemode: boolean
    type: string;
}

export interface IPaymentMethods {
    object: string;
    data: Array<IPaymentMethodData>;
    has_more: boolean;
    url: string;
}

export interface ISessionCreate {
    customer_id: string;
    price_id: string;
}

export interface ISubscriptionSchedule {
    plan_id: number;
    customer_id: string;
    company_id: string;
    coupon_code: string;
}

export interface ISubscriptionScheduleUpdateRequestBody {
    plan_id: number;
}
