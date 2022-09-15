import { FormItem } from '@/interfaces/lib/model';
import { PlanId } from '@/lib/enum';

export const prices: Array<FormItem> = [
  { value: PlanId.NOT_SUBSCRIBED, text: '未購読', disabled: true },
  { value: PlanId.FREE, text: '無料プラン' },
  { value: PlanId.STANDARD, text: '500枚プラン' },
  { value: PlanId.SPECIAL, text: '1000枚プラン' },
];
  