export interface AdminSdsAssortLogResponseUser {
  first_name: string;
  last_name: string;
  middle_name: string;
}
export interface AdminSdsAssortLogResponse {
  id: number;
  user_id: string;
  sds_id: string;
  comment: string;
  created_at: Date | null;
  user: AdminSdsAssortLogResponseUser;
}
