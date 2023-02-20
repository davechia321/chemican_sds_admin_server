import { FormItem } from '@/interfaces/lib/model';
import { PlanId, RoleId, StatusId } from '@/lib/enum';

export const prices: Array<FormItem> = [
  {
    value: PlanId.FREE.value,
    text: 'フリープラン',
    disabled: true,
  },
  // { value: PlanId.STARTER.value, text: 'スタータープラン' },
  { value: PlanId.BUSINESS.value, text: 'ビジネスプラン' },
  {
    value: PlanId.ENTERPRISE.value,
    text: 'エンタープライズプラン',
  },
];

export const adminPlans: Array<FormItem> = [
  {
    value: PlanId.FREE.value,
    text: 'フリープラン',
  },
  // { value: PlanId.STARTER.value, text: 'スタータープラン' },
  { value: PlanId.BUSINESS.value, text: 'ビジネスプラン' },
  {
    value: PlanId.ENTERPRISE.value,
    text: 'エンタープライズプラン',
  },
];

export const quotations: Array<FormItem> = [
  // { value: PlanId.STARTER.value, text: 'スタータープラン' },
  { value: PlanId.BUSINESS.value, text: 'ビジネスプラン' },
  {
    value: PlanId.ENTERPRISE.value,
    text: 'エンタープライズプラン',
  },
];

export const statusList: Array<FormItem> = [
  {
    value: StatusId.PROCESSING.value,
    text: StatusId.PROCESSING.text,
    disabled: true,
  },
  {
    value: StatusId.ANALIZED.value,
    text: StatusId.ANALIZED.text,
    disabled: true,
  },
  {
    value: StatusId.ASSISTANT_CHECKING.value,
    text: StatusId.ASSISTANT_CHECKING.text,
    disabled: true,
  },
  {
    value: StatusId.CROSSCHECKING.value,
    text: StatusId.CROSSCHECKING.text,
    disabled: true,
  },
  {
    value: StatusId.CROSSCHECK_DONE.value,
    text: StatusId.CROSSCHECK_DONE.text,
    disabled: true,
  },
  { value: StatusId.PROCESSED.value, text: StatusId.PROCESSED.text },
  { value: StatusId.COMPLETED.value, text: StatusId.COMPLETED.text },
];

export const adminStatusList: Array<FormItem> = [
  { value: StatusId.PROCESSING.value, text: StatusId.PROCESSING.adminText },
  { value: StatusId.ANALIZED.value, text: StatusId.ANALIZED.adminText },
  {
    value: StatusId.ASSISTANT_CHECKING.value,
    text: StatusId.ASSISTANT_CHECKING.adminText,
  },
  {
    value: StatusId.CROSSCHECKING.value,
    text: StatusId.CROSSCHECKING.adminText,
  },
  {
    value: StatusId.CROSSCHECK_DONE.value,
    text: StatusId.CROSSCHECK_DONE.adminText,
  },
  { value: StatusId.PROCESSED.value, text: StatusId.PROCESSED.adminText },
  { value: StatusId.COMPLETED.value, text: StatusId.COMPLETED.adminText },
];

export const pdfDisplayOptions: Array<Object> = [
  { value: 'none', name: 'なし' },
  { value: 'default', name: '標準' },
  { value: 'max', name: '拡大' },
  { value: 'min', name: '縮小' },
];

export const roleList: Array<FormItem> = [
  { value: RoleId.DEFAULT.value, text: RoleId.DEFAULT.text },
  { value: RoleId.ASSISTANT.value, text: RoleId.ASSISTANT.text },
  { value: RoleId.SUPERVISOR.value, text: RoleId.SUPERVISOR.text },
  { value: RoleId.ADMIN.value, text: RoleId.ADMIN.text },
];

export const signalWordsList: Array<FormItem> = [
  { value: 'なし', text: 'なし' },
  { value: '警告 ; Warning', text: '警告 ; Warning' },
  { value: '危険 ; Danger', text: '危険 ; Danger' },
];
