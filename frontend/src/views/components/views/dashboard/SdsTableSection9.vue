<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key) in data">
        <td class="content-item-title col-4">
          {{ LABEL_DICT[value.label] }}
        </td>
        <td v-if="!isEditing">
          <div>{{ value.text }}</div>
        </td>
        <td v-else>
          <v-text-field
            v-if="key == '19'"
            :value="value.text"
            @input="updateCondition($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '20'"
            :value="value.text"
            @input="updateFlashPoint($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '21'"
            :value="value.text"
            @input="updateUnNumber($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '25'"
            :value="value.text"
            @input="updateMeasurementMethod($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '27'"
            :value="value.text"
            @input="updateExplosives($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '28'"
            :value="value.text"
            @input="updateFlammableGases($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '29'"
            :value="value.text"
            @input="updateAerosols($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '30'"
            :value="value.text"
            @input="updateOxidizingGases($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '31'"
            :value="value.text"
            @input="updateGasesUnderPressure($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '32'"
            :value="value.text"
            @input="updateFlammableLiquids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '33'"
            :value="value.text"
            @input="updateFlammableSolids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '34'"
            :value="value.text"
            @input="updateSelfReactive($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '35'"
            :value="value.text"
            @input="updatePyrophoricLiquids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '36'"
            :value="value.text"
            @input="updatePyrophoricSolids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '37'"
            :value="value.text"
            @input="updateSelfHeating($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '38'"
            :value="value.text"
            @input="updateSubstancesAndMixtures($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '39'"
            :value="value.text"
            @input="updateOxidizingLiquids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '40'"
            :value="value.text"
            @input="updateOxidizingSolids($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '41'"
            :value="value.text"
            @input="updateOrganicPeroxides($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '42'"
            :value="value.text"
            @input="updateCorrosiveToMetals($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '43'"
            :value="value.text"
            @input="updateDesensitizedExplosives($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '44'"
            :value="value.text"
            @input="updateAcuteToxicityOral($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '45'"
            :value="value.text"
            @input="updateAcuteToxicityDermal($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '46'"
            :value="value.text"
            @input="updateAcuteToxicityInhalationGases($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '47'"
            :value="value.text"
            @input="updateAcuteToxicityInhalationVapours($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '48'"
            :value="value.text"
            @input="updateAcuteToxicityInhalationDustsAndMists($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '49'"
            :value="value.text"
            @input="updateSkinCorrosionIrritation($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '50'"
            :value="value.text"
            @input="updateSeriousEyeDamageIrritation($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '51'"
            :value="value.text"
            @input="updateRespiratorySensitization($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '52'"
            :value="value.text"
            @input="updateSkinSensitization($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '53'"
            :value="value.text"
            @input="updateGermCellMutagenicity($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '54'"
            :value="value.text"
            @input="updateCarcinogenicity($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '55'"
            :value="value.text"
            @input="updateReproductiveToxicity($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '56'"
            :value="value.text"
            @input="updateSpecificTargetOrganToxicitySingleExposure($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '57'"
            :value="value.text"
            @input="updateSpecificTargetOrganToxicityRepeatedExposure($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '58'"
            :value="value.text"
            @input="updateAspirationHazard($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '59'"
            :value="value.text"
            @input="updateHazardousToTheAquaticEnvironmentAcute($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '60'"
            :value="value.text"
            @input="updateHazardousToTheAquaticEnvironmentLongTerm($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '61'"
            :value="value.text"
            @input="updateHazardousToTheOzoneLayer($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { PropType } from 'vue';

import { LABEL_DICT } from '@/lib/constant';

export interface DataItem {
  text: string;
  label: string;
  section: number;
  page: number;
  bbox: Array<number>;
}

export interface Data {
  '19': DataItem;
  '20': DataItem;
  '21': DataItem;
  '22': DataItem;
  '25': DataItem;
  '26': DataItem;
  '27': DataItem;
  '28': DataItem;
  '29': DataItem;
  '30': DataItem;
  '31': DataItem;
  '32': DataItem;
  '33': DataItem;
  '34': DataItem;
  '35': DataItem;
  '36': DataItem;
  '37': DataItem;
  '38': DataItem;
  '39': DataItem;
  '40': DataItem;
  '41': DataItem;
  '42': DataItem;
  '43': DataItem;
  '44': DataItem;
  '45': DataItem;
  '46': DataItem;
  '47': DataItem;
  '48': DataItem;
  '49': DataItem;
  '50': DataItem;
  '51': DataItem;
  '52': DataItem;
  '53': DataItem;
  '54': DataItem;
  '55': DataItem;
  '56': DataItem;
  '57': DataItem;
  '58': DataItem;
  '59': DataItem;
  '60': DataItem;
  '61': DataItem;
}

defineProps({
  data: {
    type: Object as PropType<Data>,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const hint = '/(半角スラッシュ)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:condition', data: Object): void;
  (e: 'update:flashPoint', data: Object): void;
  (e: 'update:unNumber', data: Object): void;
  (e: 'update:measurementMethod', data: Object): void;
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

const updateCondition = (e: string) => {
  emits('update:condition', e);
};

const updateFlashPoint = (e: string) => {
  emits('update:flashPoint', e);
};

const updateUnNumber = (e: string) => {
  emits('update:unNumber', e);
};

const updateMeasurementMethod = (e: string) => {
  emits('update:measurementMethod', e);
};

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
const updateReproductiveToxicity = (e: string) => {
  emits('update:reproductiveToxicity', e);
};
const updateSpecificTargetOrganToxicitySingleExposure = (e: string) => {
  emits('update:specificTargetOrganToxicitySingleExposure', e);
};
const updateSpecificTargetOrganToxicityRepeatedExposure = (e: string) => {
  emits('update:specificTargetOrganToxicityRepeatedExposure', e);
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
</script>
