import { Sds } from '@/interfaces/model/admin/sds';
export interface PdfItem {
  id?: number;
  uuid?: string;
  name?: string;
  remainingDate?: string;
  data?: Sds;
  comment?: string;
  assistantLogId?: number;
}
