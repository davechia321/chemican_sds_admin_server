export interface User {
  uuid: string;
  name: string;
  email: string;
  company_id: string;
  is_active: boolean;
  is_superuser: boolean;
  role_id: number;
}
