import { FormItem } from '@/lib/model';
import { PlanId } from '@/lib/enum';

export const prices: Array<FormItem> = [
  { value: PlanId.NOT_SUBSCRIBED, text: '無料プラン' },
  { value: PlanId.STANDARD, text: '500枚プラン' },
  { value: PlanId.SPECIAL, text: '1000枚プラン' },
];
  