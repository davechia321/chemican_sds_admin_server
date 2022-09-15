import { User } from '@/interfaces/vuex/user';

export const NewUser = <User>{
    id: 0,
    name: '',
    email: '',
    company_id: '',
    is_active: false,
    is_superuser: false,
}