import { User } from '@/interfaces/vuex/user';
import { RoleId } from '@/lib/enum';

export const NewUser = <User>{
  uuid: '',
  name: '',
  email: '',
  company_id: '',
  role_id: RoleId.DEFAULT.value,
  is_active: false,
  is_superuser: false,
};
