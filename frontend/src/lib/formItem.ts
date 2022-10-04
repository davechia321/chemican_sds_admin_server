import { FormItem } from '@/interfaces/lib/model';
import { PlanId } from '@/lib/enum';

export const prices: Array<FormItem> = [
  {
    value: PlanId.FREE,
    text: '無料プラン',
    disabled: true,
    price: '無料',
  },
  { value: PlanId.STARTER, text: 'スタータープラン', price: '15,000円/月' },
  { value: PlanId.BUSINESS, text: 'ビジネスプラン', price: '40,000円/月' },
  {
    value: PlanId.ENTERPRISE,
    text: 'エンタープライズプラン',
    price: '100,000円/月',
  },
];
