import { FormItem } from '@/interfaces/lib/model';
import { PlanId } from '@/lib/enum';

export const prices: Array<FormItem> = [
  {
    value: PlanId.FREE.value,
    text: 'フリープラン',
    disabled: true,
  },
  { value: PlanId.STARTER.value, text: 'スタータープラン' },
  { value: PlanId.BUSINESS.value, text: 'ビジネスプラン' },
  {
    value: PlanId.ENTERPRISE.value,
    text: 'エンタープライズプラン',
  },
];

export const quotations: Array<FormItem> = [
  { value: PlanId.STARTER.value, text: 'スタータープラン' },
  { value: PlanId.BUSINESS.value, text: 'ビジネスプラン' },
  {
    value: PlanId.ENTERPRISE.value,
    text: 'エンタープライズプラン',
  },
];

export const pdfDisplayOptions: Array<Object> = [
  { value: 'none', name: 'なし' },
  { value: 'default', name: '標準' },
  { value: 'max', name: '拡大' },
  { value: 'min', name: '縮小' },
];
