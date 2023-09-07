export interface GetDynamicLists {
  total: number;
  dynamic_lists: Array<{
    id: number;
    name: string;
    description: string;
    created_by: string;
    total: number;
    updated_at: string;
  }>;
}
