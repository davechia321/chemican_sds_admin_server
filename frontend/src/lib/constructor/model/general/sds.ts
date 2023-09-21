import { Sds, SdsSection9 } from '@/interfaces/model/general/sds';

export const NewSds: Sds = {
  id: 0,
  uuid: '',
  name: '',
  status_id: 0,
  timestamp: 0,
  note: '',
  company_id: '',
  updated_by: '',
  published_at: null,
  revised_at: null,
  created_at: '',
  updated_at: '',
  deleted_at: null,
  sds_products: [],
  sds_section8_list: [],
  sds_section14: {
    id: 0,
    sds_id: '',
    un_number: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  },
};

export const NewSdsSection9: SdsSection9 = {
  id: 0,
  sds_id: '',
  sds_product_id: 0,
  condition: '',
  form: '',
  physical_condition: '',
  flash_point: '',
  measurement_method: '',
  flash_point_list: [],
  boiling_point_list: [],
  created_at: '',
  updated_at: '',
  deleted_at: null,
}
