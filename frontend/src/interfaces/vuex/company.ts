export interface Company {
  name: string;
  uuid: string;
  phone: string;
  plan_id: number;
  uploaded_file_number: number;
  customer_id: string;
  subscription_id: string;
  next_paid_at: Date | null;
  renewed_at: Date | null;
  subscribed_at: Date | null;
}
