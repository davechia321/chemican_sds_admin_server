export interface AdminSdsAssortLogResponseUser {
  name: string;
}
export interface AdminSdsAssortLogResponse {
  id: number;
  user_id: string;
  sds_id: string;
  comment: string;
  created_at: Date | null;
  user: AdminSdsAssortLogResponseUser;
}
