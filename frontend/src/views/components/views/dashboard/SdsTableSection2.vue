<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key) in data">
        <td class="content-item-title col-4" v-if="key == '27'">爆発物</td>
        <td class="content-item-title col-4" v-else-if="key == '28'">
          可燃性ガス
        </td>
        <td class="content-item-title col-4" v-else-if="key == '29'">
          エアゾール
        </td>
        <td class="content-item-title col-4" v-else-if="key == '30'">
          酸化性ガス
        </td>
        <td class="content-item-title col-4" v-else-if="key == '31'">
          高圧ガス
        </td>
        <td class="content-item-title col-4" v-else-if="key == '32'">
          引火性液体
        </td>
        <td class="content-item-title col-4" v-else-if="key == '33'">
          可燃性固体
        </td>
        <td class="content-item-title col-4" v-else-if="key == '34'">
          自己反応性化学品
        </td>
        <td class="content-item-title col-4" v-else-if="key == '35'">
          自然発火性液体
        </td>
        <td class="content-item-title col-4" v-else-if="key == '36'">
          自然発火性固体
        </td>
        <td class="content-item-title col-4" v-else-if="key == '37'">
          自己発熱性化学品
        </td>
        <td class="content-item-title col-4" v-else-if="key == '38'">
          水反応可燃性化学品
        </td>
        <td class="content-item-title col-4" v-else-if="key == '39'">
          酸化性液体
        </td>
        <td class="content-item-title col-4" v-else-if="key == '40'">
          酸化性固体
        </td>
        <td class="content-item-title col-4" v-else-if="key == '41'">
          有機過酸化物
        </td>
        <td class="content-item-title col-4" v-else-if="key == '42'">
          金属腐食性化学品
        </td>
        <td class="content-item-title col-4" v-else-if="key == '43'">
          鈍性化爆発物
        </td>
        <td class="content-item-title col-4" v-else-if="key == '44'">
          急性毒性（経口）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '45'">
          急性毒性（経皮）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '46'">
          急性毒性（吸入：ガス）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '47'">
          急性毒性（吸入：蒸気）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '48'">
          急性毒性（吸入：粉塵）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '48'">
          急性毒性（吸入：ミスト）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '49'">
          皮膚腐食性／刺激性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '50'">
          眼に対する重篤な損傷性／眼刺激性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '51'">
          呼吸器感作性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '52'">
          皮膚感作性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '53'">
          生殖細胞変異原性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '53'">
          生殖細胞変異原性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '54'">
          発がん性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '55'">
          生殖毒性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '56'">
          特定標的臓器毒性（単回暴露）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '57'">
          特定標的臓器毒性（反復暴露）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '58'">
          誤えん有害性
        </td>
        <td class="content-item-title col-4" v-else-if="key == '59'">
          水生環境有害性　短期（急性）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '60'">
          水生環境有害性　長期（慢性）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '61'">
          オゾン層への有害性
        </td>
        <td class="content-item-title col-4" v-else>
          {{ data.key }}
        </td>
        <td v-if="isEditing">
          <v-text-field
            v-if="key == '27' && isEditing"
            :value="value.text"
            @input="updateExplosives($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '28' && isEditing"
            :value="value.text"
            @input="updateFlammableGases($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '29' && isEditing"
            :value="value.text"
            @input="updateAerosols($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '30' && isEditing"
            :value="value.text"
            @input="updateOxidizingGases($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '31' && isEditing"
            :value="value.text"
            @input="updateGasesUnderPressure($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '32' && isEditing"
            :value="value.text"
            @input="updateFlammableLiquids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '33' && isEditing"
            :value="value.text"
            @input="updateFlammableSolids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '34' && isEditing"
            :value="value.text"
            @input="updateSelfReactive($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '35' && isEditing"
            :value="value.text"
            @input="updatePyrophoricLiquids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '36' && isEditing"
            :value="value.text"
            @input="updatePyrophoricSolids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '37' && isEditing"
            :value="value.text"
            @input="updateSelfHeating($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '38' && isEditing"
            :value="value.text"
            @input="updateSubstancesAndMixtures($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '39' && isEditing"
            :value="value.text"
            @input="updateOxidizingLiquids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '40' && isEditing"
            :value="value.text"
            @input="updateOxidizingSolids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '41' && isEditing"
            :value="value.text"
            @input="updateOrganicPeroxides($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '42' && isEditing"
            :value="value.text"
            @input="updateCorrosiveToMetals($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '43' && isEditing"
            :value="value.text"
            @input="updateDesensitizedExplosives($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '44' && isEditing"
            :value="value.text"
            @input="updateAcuteToxicityOral($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '45' && isEditing"
            :value="value.text"
            @input="updateAcuteToxicityDermal($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '46' && isEditing"
            :value="value.text"
            @input="updateAcuteToxicityInhalationGases($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '47' && isEditing"
            :value="value.text"
            @input="updateAcuteToxicityInhalationVapours($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '48' && isEditing"
            :value="value.text"
            @input="updateAcuteToxicityInhalationDustsAndMists($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '49' && isEditing"
            :value="value.text"
            @input="updateSkinCorrosionIrritation($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '50' && isEditing"
            :value="value.text"
            @input="updateSeriousEyeDamageIrritation($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '51' && isEditing"
            :value="value.text"
            @input="updateRespiratorySensitization($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '52' && isEditing"
            :value="value.text"
            @input="updateSkinSensitization($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '53' && isEditing"
            :value="value.text"
            @input="updateGermCellMutagenicity($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '54' && isEditing"
            :value="value.text"
            @input="updateCarcinogenicity($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-combobox
            v-if="key == '55' && isEditing"
            :value="bindData(value)"
            @input="updateReproductiveToxicity($event)"
            name="cas"
            :label="LABEL_DICT[value.label]"
            clearable
            chips
            deletable-chips
            multiple
            hint="1つの値を入力し終えたら、Enterを押して確定してください。"
          />
          <v-combobox
            v-if="key == '56' && isEditing"
            :value="bindData(value)"
            @input="updateSpecificTargetOrganToxicitySingleExposure($event)"
            name="cas"
            :label="LABEL_DICT[value.label]"
            clearable
            chips
            deletable-chips
            multiple
            hint="1つの値を入力し終えたら、Enterを押して確定してください。"
          />
          <v-combobox
            v-if="key == '57' && isEditing"
            :value="bindData(value)"
            @input="updateSpecificTargetOrganToxicityRepeatedExposure($event)"
            name="cas"
            :label="LABEL_DICT[value.label]"
            clearable
            chips
            deletable-chips
            multiple
            hint="1つの値を入力し終えたら、Enterを押して確定してください。"
          />
          <v-text-field
            v-if="key == '58' && isEditing"
            :value="value.text"
            @input="updateAspirationHazard($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '59' && isEditing"
            :value="value.text"
            @input="updateHazardousToTheAquaticEnvironmentAcute($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '60' && isEditing"
            :value="value.text"
            @input="updateHazardousToTheAquaticEnvironmentLongTerm($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '61' && isEditing"
            :value="value.text"
            @input="updateHazardousToTheOzoneLayer($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
        </td>
        <td v-else>
          <div v-if="['55', '56', '57'].includes(key)">
            <v-chip label small v-for="v in bindData(value)" class="mx-1 my-1">
              <strong>{{ v }}</strong>
            </v-chip>
          </div>
          <div v-else>{{ value.text }}</div>
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { LABEL_DICT } from '@/lib/constant';

export interface SdsDataDetail {
  text: string;
  section: number;
  label: string;
  page: number;
  bbox: Array<number>;
}

defineProps({
  data: {
    type: Object,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const hint = '|(半角バーティカルバー)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:explosives', data: Object): void;
  (e: 'update:flammableGases', data: Object): void;
  (e: 'update:aerosols', data: Object): void;
  (e: 'update:oxidizingGases', data: Object): void;
  (e: 'update:gasesUnderPressure', data: Object): void;
  (e: 'update:flammableLiquids', data: Object): void;
  (e: 'update:flammableSolids', data: Object): void;
  (e: 'update:selfReactive', data: Object): void;
  (e: 'update:pyrophoricLiquids', data: Object): void;
  (e: 'update:pyrophoricSolids', data: Object): void;
  (e: 'update:selfHeating', data: Object): void;
  (e: 'update:substancesAndMixtures', data: Object): void;
  (e: 'update:oxidizingLiquids', data: Object): void;
  (e: 'update:oxidizingSolids', data: Object): void;
  (e: 'update:organicPeroxides', data: Object): void;
  (e: 'update:corrosiveToMetals', data: Object): void;
  (e: 'update:desensitizedExplosives', data: Object): void;
  (e: 'update:acuteToxicityOral', data: Object): void;
  (e: 'update:acuteToxicityDermal', data: Object): void;
  (e: 'update:acuteToxicityInhalationGases', data: Object): void;
  (e: 'update:acuteToxicityInhalationVapours', data: Object): void;
  (e: 'update:acuteToxicityInhalationDustsAndMists', data: Object): void;
  (e: 'update:skinCorrosionIrritation', data: Object): void;
  (e: 'update:seriousEyeDamageIrritation', data: Object): void;
  (e: 'update:respiratorySensitization', data: Object): void;
  (e: 'update:skinSensitization', data: Object): void;
  (e: 'update:germCellMutagenicity', data: Object): void;
  (e: 'update:carcinogenicity', data: Object): void;
  (e: 'update:reproductiveToxicity', data: Object): void;
  (e: 'update:specificTargetOrganToxicitySingleExposure', data: Object): void;
  (e: 'update:specificTargetOrganToxicityRepeatedExposure', data: Object): void;
  (e: 'update:aspirationHazard', data: Object): void;
  (e: 'update:hazardousToTheAquaticEnvironmentAcute', data: Object): void;
  (e: 'update:hazardousToTheAquaticEnvironmentLongTerm', data: Object): void;
  (e: 'update:hazardousToTheOzoneLayer', data: Object): void;
}>();

const updateExplosives = (e: string) => {
  emits('update:explosives', e);
};

const updateFlammableGases = (e: string) => {
  emits('update:flammableGases', e);
};
const updateAerosols = (e: string) => {
  emits('update:aerosols', e);
};
const updateOxidizingGases = (e: string) => {
  emits('update:oxidizingGases', e);
};
const updateGasesUnderPressure = (e: string) => {
  emits('update:gasesUnderPressure', e);
};
const updateFlammableLiquids = (e: string) => {
  emits('update:flammableLiquids', e);
};
const updateFlammableSolids = (e: string) => {
  emits('update:flammableSolids', e);
};
const updateSelfReactive = (e: string) => {
  emits('update:selfReactive', e);
};
const updatePyrophoricLiquids = (e: string) => {
  emits('update:pyrophoricLiquids', e);
};
const updatePyrophoricSolids = (e: string) => {
  emits('update:pyrophoricSolids', e);
};
const updateSelfHeating = (e: string) => {
  emits('update:selfHeating', e);
};
const updateSubstancesAndMixtures = (e: string) => {
  emits('update:substancesAndMixtures', e);
};
const updateOxidizingLiquids = (e: string) => {
  emits('update:oxidizingLiquids', e);
};
const updateOxidizingSolids = (e: string) => {
  emits('update:oxidizingSolids', e);
};
const updateOrganicPeroxides = (e: string) => {
  emits('update:organicPeroxides', e);
};
const updateCorrosiveToMetals = (e: string) => {
  emits('update:corrosiveToMetals', e);
};
const updateDesensitizedExplosives = (e: string) => {
  emits('update:desensitizedExplosives', e);
};
const updateAcuteToxicityOral = (e: string) => {
  emits('update:acuteToxicityOral', e);
};
const updateAcuteToxicityDermal = (e: string) => {
  emits('update:acuteToxicityDermal', e);
};
const updateAcuteToxicityInhalationGases = (e: string) => {
  emits('update:acuteToxicityInhalationGases', e);
};
const updateAcuteToxicityInhalationVapours = (e: string) => {
  emits('update:acuteToxicityInhalationVapours', e);
};
const updateAcuteToxicityInhalationDustsAndMists = (e: string) => {
  emits('update:acuteToxicityInhalationDustsAndMists', e);
};
const updateSkinCorrosionIrritation = (e: string) => {
  emits('update:skinCorrosionIrritation', e);
};
const updateSeriousEyeDamageIrritation = (e: string) => {
  emits('update:seriousEyeDamageIrritation', e);
};
const updateRespiratorySensitization = (e: string) => {
  emits('update:respiratorySensitization', e);
};
const updateSkinSensitization = (e: string) => {
  emits('update:skinSensitization', e);
};
const updateGermCellMutagenicity = (e: string) => {
  emits('update:germCellMutagenicity', e);
};
const updateCarcinogenicity = (e: string) => {
  emits('update:carcinogenicity', e);
};
const updateAspirationHazard = (e: string) => {
  emits('update:aspirationHazard', e);
};
const updateHazardousToTheAquaticEnvironmentAcute = (e: string) => {
  emits('update:hazardousToTheAquaticEnvironmentAcute', e);
};
const updateHazardousToTheAquaticEnvironmentLongTerm = (e: string) => {
  emits('update:hazardousToTheAquaticEnvironmentLongTerm', e);
};
const updateHazardousToTheOzoneLayer = (e: string) => {
  emits('update:hazardousToTheOzoneLayer', e);
};

const bindData = (dataList: Array<SdsDataDetail>): Array<string> => {
  return dataList.map((x: SdsDataDetail) => {
    return x.text;
  });
};

const updateReproductiveToxicity = (e: Array<string>) => {
  const emitData: Array<SdsDataDetail> = e.map((text: string) => {
    return {
      text: text,
      section: 2,
      label: '55_Reproductive toxicity',
      page: 0,
      bbox: [0, 0, 0, 0],
    };
  });
  emits('update:reproductiveToxicity', emitData);
};

const updateSpecificTargetOrganToxicitySingleExposure = (e: Array<string>) => {
  const emitData: Array<SdsDataDetail> = e.map((text: string) => {
    return {
      text: text,
      section: 3,
      label: '56_Specific target organ toxicity - Single exposure',
      page: 0,
      bbox: [0, 0, 0, 0],
    };
  });
  emits('update:specificTargetOrganToxicitySingleExposure', emitData);
};

const updateSpecificTargetOrganToxicityRepeatedExposure = (
  e: Array<string>
) => {
  const emitData: Array<SdsDataDetail> = e.map((text: string) => {
    return {
      text: text,
      section: 3,
      label: '57_Specific target organ toxicity - Repeated exposure',
      page: 0,
      bbox: [0, 0, 0, 0],
    };
  });
  emits('update:specificTargetOrganToxicityRepeatedExposure', emitData);
};
</script>
