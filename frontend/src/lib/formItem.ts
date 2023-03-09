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
  { value: StatusId.ERROR.value, text: StatusId.ERROR.text, disabled: true },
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
  { value: StatusId.ERROR.value, text: StatusId.ERROR.adminText },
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
  { value: RoleId.MANAGER.value, text: RoleId.MANAGER.text },
  { value: RoleId.ADMIN.value, text: RoleId.ADMIN.text },
];

export const signalWordsList: Array<FormItem> = [
  { value: 'なし', text: 'なし' },
  { value: '警告 ; Warning', text: '警告 ; Warning' },
  { value: '危険 ; Danger', text: '危険 ; Danger' },
];

export const skinProtectionList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: 'あり', text: 'あり' },
];

export const section8ACGIHCateoryList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: 'TLV-TWA', text: 'TLV-TWA' },
  { value: 'TLV-STEL', text: 'TLV-STEL' },
  { value: 'C(Ceiling)', text: 'C(Ceiling)' },
];

export const section8DNELDMELCateoryUserList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: '作業者 ; Worker', text: '作業者 ; Worker' },
  { value: '消費者 ; Consumer DNEL', text: '消費者 ; Consumer DNEL' },
  { value: 'その他 ; Other', text: 'その他 ; Other' },
];

export const section8DNELDMELCateoryTermList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: 'Long-term', text: 'Long-term' },
  { value: 'Short-term', text: 'Short-term' },
];

export const section8DNELDMELCateoryDustRouteList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: '経皮 ; Dermal', text: '経皮 ; Dermal' },
  { value: '吸入 ; Inhalation', text: '吸入 ; Inhalation' },
  { value: '経口 ; Oral', text: '経口 ; Oral' },
  { value: 'その他 ; Other', text: 'その他 ; Other' },
];

export const section8DNELDMELCateoryMeasurementList: Array<FormItem> = [
  { value: '-', text: '-' },
  { value: 'Systemic', text: 'Systemic' },
  { value: 'Local', text: 'Local' },
];

export const section8JSOHCategoryConcentrationList: Array<FormItem> = [
  { value: '-', text: '-' },
  {
    value: '許容濃度 ; Allowable Concentration',
    text: '許容濃度 ; Allowable Concentration',
  },
  {
    value: '最大許容濃度 ; Maximum Permissible Concentration ; Ceiling',
    text: '最大許容濃度 ; Maximum Permissible Concentration ; Ceiling',
  },
];

export const section8JSOHCategoryDustList: Array<FormItem> = [
  { value: '-', text: '-' },
  {
    value: '第1種粉塵 ; Class1',
    text: '第1種粉塵 ; Class1',
  },
  {
    value: '第2種粉塵 ; Class2',
    text: '第2種粉塵 ; Class2',
  },
  {
    value: '第3種粉塵 ; Class3',
    text: '第3種粉塵 ; Class3',
  },
];

export const section8JSOHCategoryDustRespirableList: Array<FormItem> = [
  { value: '-', text: '-' },
  {
    value: '吸入性粉じん ; Inhalant',
    text: '吸入性粉じん ; Inhalant',
  },
  {
    value: '総粉じん ; Total',
    text: '総粉じん ; Total',
  },
  {
    value: 'その他 ; Other',
    text: 'その他 ; Other',
  },
];
