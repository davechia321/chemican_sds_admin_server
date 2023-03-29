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

export const textFormList: Array<FormItem> = [{ value: '-', text: '-' }];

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

export const section2GhsBombList: Array<FormItem> = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  {
    text: '不安定爆発物 ; Unstable Explosive',
    value: '不安定爆発物 ; Unstable Explosive',
  },
  { text: '等級 1.1 ; Division 1.1', value: '等級 1.1 ; Division 1.1' },
  { text: '等級 1.2 ; Division 1.2', value: '等級 1.2 ; Division 1.2' },
  { text: '等級 1.3 ; Division 1.3', value: '等級 1.3 ; Division 1.3' },
  { text: '等級 1.4 ; Division 1.4', value: '等級 1.4 ; Division 1.4' },
  { text: '等級 1.5 ; Division 1.5', value: '等級 1.5 ; Division 1.5' },
  { text: '等級 1.6 ; Division 1.6', value: '等級 1.6 ; Division 1.6' },
];

export const section2GhsFlammableGasesList: Array<FormItem> = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];

export const section2GhsAerosolsList: Array<FormItem> = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];

export const section2GhsOxidizingGasesList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];

export const section2GhsGasesUnderPressureList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '圧縮ガス ; Compressed gas', value: '圧縮ガス ; Compressed gas' },
  { text: '液化ガス ; Liquefied gas', value: '液化ガス ; Liquefied gas' },
  {
    text: '深冷液化ガス ; Refrigerated liquefied gas',
    value: '深冷液化ガス ; Refrigerated liquefied gas',
  },
  { text: '溶解ガス ; Dissolved gas', value: '溶解ガス ; Dissolved gas' },
];

export const section2GhsFlammableLiquidsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
];
export const section2GhsFlammableSolidsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsSelfReactiveList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: 'タイプ A ; TypeA', value: 'タイプ A ; TypeA' },
  { text: 'タイプ B ; TypeB', value: 'タイプ B ; TypeB' },
  { text: 'タイプ C ; TypeC', value: 'タイプ C ; TypeC' },
  { text: 'タイプ D ; TypeD', value: 'タイプ D ; TypeD' },
  { text: 'タイプ E ; TypeE', value: 'タイプ E ; TypeE' },
  { text: 'タイプ F ; TypeF', value: 'タイプ F ; TypeF' },
  { text: 'タイプ G ; TypeG', value: 'タイプ G ; TypeG' },
];
export const section2GhsPyrophoricLiquidsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
export const section2GhsPyrophoricSolidsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
export const section2GhsSelfHeatingList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsSubstancesAndMixturesList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsOxidizingLiquidsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsOxidizingSolidsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsOrganicPeroxidesList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: 'タイプ A ; TypeA', value: 'タイプ A ; TypeA' },
  { text: 'タイプ B ; TypeB', value: 'タイプ B ; TypeB' },
  { text: 'タイプ C ; TypeC', value: 'タイプ C ; TypeC' },
  { text: 'タイプ D ; TypeD', value: 'タイプ D ; TypeD' },
  { text: 'タイプ E ; TypeE', value: 'タイプ E ; TypeE' },
  { text: 'タイプ F ; TypeF', value: 'タイプ F ; TypeF' },
  { text: 'タイプ G ; TypeG', value: 'タイプ G ; TypeG' },
];
export const section2GhsCorrosiveToMetalsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
export const section2GhsDesensitizedExplosivesList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
];
export const section2GhsAcuteToxicityOralList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityDermalList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityInhalationGasesList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityInhalationVapoursList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityInhalationDustsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsAcuteToxicityInhalationMistsList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
  { text: '区分5 ; Category5', value: '区分5 ; Category5' },
];
export const section2GhsSkinCorrosionIrritationList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
  { text: '区分1C ; Category1C', value: '区分1C ; Category1C' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsSeriousEyeDamageIrritationList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分2A ; Category2A', value: '区分2A ; Category2A' },
  { text: '区分2B ; Category2B', value: '区分2B ; Category2B' },
];
export const section2GhsRespiratorySensitizationList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
];
export const section2GhsSkinSensitizationList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
export const section2GhsGermCellMutagenicityList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsCarcinogenicityList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsReproductiveToxicitiesList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分1A ; Category1A', value: '区分1A ; Category1A' },
  { text: '区分1B ; Category1B', value: '区分1B ; Category1B' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsReproductiveHazardsList = [
  { text: '-', value: '-' },
  {
    text: '授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation',
    value:
      '授乳に対するまたは授乳を介した影響 ; Effects on or Through Lactation',
  },
  {
    text: '授乳影響 ; Lactation Effects',
    value: '授乳影響 ; Lactation Effects',
  },
  { text: '奇形 ; Malformations', value: '奇形 ; Malformations' },
  { text: '体重減少 ; Weight Loss', value: '体重減少 ; Weight Loss' },
  { text: '水頭症 ; Hydrocephalus', value: '水頭症 ; Hydrocephalus' },
  {
    text: '骨化遅延 ; Ossification Delay',
    value: '骨化遅延 ; Ossification Delay',
  },
  {
    text: '発生への影響 ; Developmental Effects',
    value: '発生への影響 ; Developmental Effects',
  },
];
export const section2GhsSpecificTargetOrganToxicitySingleExposuresList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsSpecificTargetOrganToxicitySingleHazardsList = [
  { text: '-', value: '-' },
  { text: '呼吸器 ; Respiratory Tract', value: '呼吸器 ; Respiratory Tract' },
  {
    text: '呼吸器系 ; Respiratory System',
    value: '呼吸器系 ; Respiratory System',
  },
  { text: '肺 ; Lung', value: '肺 ; Lung' },
  {
    text: '気道刺激性 ; Respiratory Tract Irritation',
    value: '気道刺激性 ; Respiratory Tract Irritation',
  },
  { text: '神経系 ; Nervous System', value: '神経系 ; Nervous System' },
  {
    text: '中枢神経系 ; Central Nervous System',
    value: '中枢神経系 ; Central Nervous System',
  },
  { text: '腎臓 ; Kidney', value: '腎臓 ; Kidney' },
  {
    text: '全身毒性 ; Systemic Toxicity',
    value: '全身毒性 ; Systemic Toxicity',
  },
  { text: '肝臓 ; Liver', value: '肝臓 ; Liver' },
  { text: '血液 ; Blood', value: '血液 ; Blood' },
  { text: '気管支 ; Bronchial', value: '気管支 ; Bronchial' },
  { text: '血液系 ; Blood System', value: '血液系 ; Blood System' },
  { text: '副腎 ; Adrenal Gland', value: '副腎 ; Adrenal Gland' },
  { text: '聴覚器 ; Auditory System', value: '聴覚器 ; Auditory System' },
  {
    text: '自律神経系 ; Autonomic Nervous System',
    value: '自律神経系 ; Autonomic Nervous System',
  },
  {
    text: '血液凝固系 ; Blood Coagulation System',
    value: '血液凝固系 ; Blood Coagulation System',
  },
  {
    text: '造血系 ; Hematopoietic System',
    value: '造血系 ; Hematopoietic System',
  },
  {
    text: '心血管系 ; Cardiovascular System',
    value: '心血管系 ; Cardiovascular System',
  },
  { text: '血管系 ; Vascular System', value: '血管系 ; Vascular System' },
  { text: '骨 ; Bone', value: '骨 ; Bone' },
  { text: '脳 ; Brain', value: '脳 ; Brain' },
  { text: 'じん肺 ; Pneumoconiosis', value: 'じん肺 ; Pneumoconiosis' },
  {
    text: '麻酔性 ; Anesthetic Properties',
    value: '麻酔性 ; Anesthetic Properties',
  },
  {
    text: '麻酔作用 ; Anesthetic Effects',
    value: '麻酔作用 ; Anesthetic Effects',
  },
  {
    text: '麻酔効果 ; Anesthetic Effect',
    value: '麻酔効果 ; Anesthetic Effect',
  },
  {
    text: '骨化遅延 ; Ossification Delay',
    value: '骨化遅延 ; Ossification Delay',
  },
  {
    text: '末梢神経系 ; Peripheral Nervous System',
    value: '末梢神経系 ; Peripheral Nervous System',
  },
  { text: '脾臓 ; Spleen', value: '脾臓 ; Spleen' },
];
export const section2GhsSpecificTargetOrganToxicityRepeatedExposuresList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsSpecificTargetOrganToxicityRepeatedHazardsList = [
  { text: '-', value: '-' },
  { text: '呼吸器 ; Respiratory Tract', value: '呼吸器 ; Respiratory Tract' },
  {
    text: '呼吸器系 ; Respiratory System',
    value: '呼吸器系 ; Respiratory System',
  },
  { text: '肺 ; Lung', value: '肺 ; Lung' },
  {
    text: '気道刺激性 ; Respiratory Tract Irritation',
    value: '気道刺激性 ; Respiratory Tract Irritation',
  },
  { text: '神経系 ; Nervous System', value: '神経系 ; Nervous System' },
  {
    text: '中枢神経系 ; Central Nervous System',
    value: '中枢神経系 ; Central Nervous System',
  },
  { text: '腎臓 ; Kidney', value: '腎臓 ; Kidney' },
  {
    text: '全身毒性 ; Systemic Toxicity',
    value: '全身毒性 ; Systemic Toxicity',
  },
  { text: '肝臓 ; Liver', value: '肝臓 ; Liver' },
  { text: '血液 ; Blood', value: '血液 ; Blood' },
  { text: '気管支 ; Bronchial', value: '気管支 ; Bronchial' },
  { text: '血液系 ; Blood System', value: '血液系 ; Blood System' },
  { text: '副腎 ; Adrenal Gland', value: '副腎 ; Adrenal Gland' },
  { text: '聴覚器 ; Auditory System', value: '聴覚器 ; Auditory System' },
  {
    text: '自律神経系 ; Autonomic Nervous System',
    value: '自律神経系 ; Autonomic Nervous System',
  },
  {
    text: '血液凝固系 ; Blood Coagulation System',
    value: '血液凝固系 ; Blood Coagulation System',
  },
  {
    text: '造血系 ; Hematopoietic System',
    value: '造血系 ; Hematopoietic System',
  },
  {
    text: '心血管系 ; Cardiovascular System',
    value: '心血管系 ; Cardiovascular System',
  },
  { text: '血管系 ; Vascular System', value: '血管系 ; Vascular System' },
  { text: '骨 ; Bone', value: '骨 ; Bone' },
  { text: '脳 ; Brain', value: '脳 ; Brain' },
  { text: 'じん肺 ; Pneumoconiosis', value: 'じん肺 ; Pneumoconiosis' },
  {
    text: '麻酔性 ; Anesthetic Properties',
    value: '麻酔性 ; Anesthetic Properties',
  },
  {
    text: '麻酔作用 ; Anesthetic Effects',
    value: '麻酔作用 ; Anesthetic Effects',
  },
  {
    text: '麻酔効果 ; Anesthetic Effect',
    value: '麻酔効果 ; Anesthetic Effect',
  },
  {
    text: '骨化遅延 ; Ossification Delay',
    value: '骨化遅延 ; Ossification Delay',
  },
  {
    text: '末梢神経系 ; Peripheral Nervous System',
    value: '末梢神経系 ; Peripheral Nervous System',
  },
  { text: '脾臓 ; Spleen', value: '脾臓 ; Spleen' },
];
export const section2GhsAspirationHazardList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
];
export const section2GhsHazardousToTheAquaticEnvironmentAcuteList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
];
export const section2GhsHazardousToTheAquaticEnvironmentLongTermList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
  { text: '区分2 ; Category2', value: '区分2 ; Category2' },
  { text: '区分3 ; Category3', value: '区分3 ; Category3' },
  { text: '区分4 ; Category4', value: '区分4 ; Category4' },
];
export const section2GhsHazardousToTheOzoneLayerList = [
  {
    text: '区分外・分類できない・分類対象外・該当データなし ; Classification not possible・Not classified (Not applicable)',
    value: '-',
  },
  { text: '区分1 ; Category1', value: '区分1 ; Category1' },
];
