import { Company } from '@/interfaces/vuex/company';
import { PlanId } from '@/lib/enum';

export const NewCompany = <Company>{
    name: '',
    uuid: '',
    plan_id: PlanId.NOT_SUBSCRIBED,
    customer_id: '',
    subscription_id: '',
    next_paid_at: null,
    renewed_at: null,
}