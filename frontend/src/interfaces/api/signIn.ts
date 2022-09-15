export interface SignUpRequestBody {
    email: string;
    name: string;
    password: string;
    company_name: string;
}

export interface SignUpResponse {
    email: string;
    name: string;
    password: string;
    company_name: string;
}
