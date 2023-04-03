import { User } from '@/interfaces/vuex/user';
import { RoleId } from '@/lib/enum';

export const NewUser = <User>{
  uuid: '',
  first_name: '',
  last_name: '',
  middle_name: '',
  email: '',
  company_id: '',
  role_id: RoleId.DEFAULT.value,
  is_active: false,
  phone: '',
  department: '',
  position: '',
};
