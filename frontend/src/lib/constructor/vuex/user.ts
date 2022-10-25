import { User } from '@/interfaces/vuex/user';

export const NewUser = <User>{
  uuid: '',
  name: '',
  email: '',
  company_id: '',
  is_active: false,
  is_superuser: false,
};
