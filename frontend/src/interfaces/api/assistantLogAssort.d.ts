export interface AdminCompanySdsAssortLogResponseUser {
  name: string;
}
export interface AdminCompanySdsAssortLogResponse {
  id: number;
  user_id: string;
  sds_id: string;
  comment: string;
  created_at: Date | null;
  user: AdminCompanySdsAssortLogResponseUser;
}
