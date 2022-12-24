<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="content-item-title col-4">爆発物</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="explosives"
            @input="updateExplosives"
            name="explosives"
            label="爆発物"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ explosives }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">可燃性ガス</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="flammableGases"
            @input="updateFlammableGases"
            name="flammableGases"
            label="可燃性ガス"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ flammableGases }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">エアゾール</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="aerosols"
            @input="updateAerosols"
            name="aerosols"
            label="エアゾール"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ aerosols }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">酸化性ガス</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="oxidizingGases"
            @input="updateOxidizingGases"
            name="oxidizingGases"
            label="酸化性ガス"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ oxidizingGases }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">高圧ガス</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="gasesUnderPressure"
            @input="updateGasesUnderPressure"
            name="gasesUnderPressure"
            label="高圧ガス"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ gasesUnderPressure }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">引火性液体</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="flammableLiquids"
            @input="updateFlammableLiquids"
            name="flammableLiquids"
            label="引火性液体"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ flammableLiquids }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">可燃性固体</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="flammableSolids"
            @input="updateFlammableSolids"
            name="flammableSolids"
            label="可燃性固体"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ flammableSolids }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">自己反応性化学品</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="selfReactive"
            @input="updateSelfReactive"
            name="selfReactive"
            label="自己反応性化学品"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ selfReactive }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">自然発火性液体</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="pyrophoricLiquids"
            @input="updatePyrophoricLiquids"
            name="pyrophoricLiquids"
            label="自然発火性液体"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ pyrophoricLiquids }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">自然発火性固体</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="pyrophoricSolids"
            @input="updatePyrophoricSolids"
            name="pyrophoricSolids"
            label="自然発火性固体"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ pyrophoricSolids }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">自己発熱性化学品</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="selfHeating"
            @input="updateSelfHeating"
            name="selfHeating"
            label="自己発熱性化学品"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ selfHeating }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">水反応可燃性化学品</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="substancesAndMixtures"
            @input="updateSubstancesAndMixtures"
            name="substancesAndMixtures"
            label="水反応可燃性化学品"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ substancesAndMixtures }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">酸化性液体</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="oxidizingLiquids"
            @input="updateOxidizingLiquids"
            name="oxidizingLiquids"
            label="酸化性液体"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ oxidizingLiquids }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">酸化性固体</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="oxidizingSolids"
            @input="updateOxidizingSolids"
            name="oxidizingSolids"
            label="酸化性固体"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ oxidizingSolids }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">有機過酸化物</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="organicPeroxides"
            @input="updateOrganicPeroxides"
            name="organicPeroxides"
            label="酸化性固体"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ organicPeroxides }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">金属腐食性化学品</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="corrosiveToMetals"
            @input="updateCorrosiveToMetals"
            name="corrosiveToMetals"
            label="金属腐食性化学品"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ corrosiveToMetals }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">鈍性化爆発物</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="desensitizedExplosives"
            @input="updateDesensitizedExplosives"
            name="desensitizedExplosives"
            label="鈍性化爆発物"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ desensitizedExplosives }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">急性毒性（経口）</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="acuteToxicityOral"
            @input="updateAcuteToxicityOral"
            name="acuteToxicityOral"
            label="急性毒性（経口）"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ acuteToxicityOral }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">急性毒性（経皮）</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="acuteToxicityDermal"
            @input="updateAcuteToxicityDermal"
            name="acuteToxicityOral"
            label="急性毒性（経皮）"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ acuteToxicityDermal }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">急性毒性（吸入：ガス）</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="acuteToxicityInhalationGases"
            @input="updateAcuteToxicityInhalationGases"
            name="acuteToxicityInhalationGases"
            label="急性毒性（吸入：ガス）"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ acuteToxicityInhalationGases }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">急性毒性（吸入：蒸気）</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="acuteToxicityInhalationVapours"
            @input="updateAcuteToxicityInhalationVapours"
            name="acuteToxicityInhalationVapours"
            label="急性毒性（吸入：蒸気）"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ acuteToxicityInhalationVapours }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">急性毒性（吸入：粉塵）</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="acuteToxicityInhalationDusts"
            @input="updateAcuteToxicityInhalationDusts"
            name="acuteToxicityInhalationDusts"
            label="急性毒性（吸入：粉塵）"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ acuteToxicityInhalationDusts }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">急性毒性（吸入：ミスト）</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="acuteToxicityInhalationMists"
            @input="updateAcuteToxicityInhalationMists"
            name="acuteToxicityInhalationMists"
            label="急性毒性（吸入：ミスト）"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ acuteToxicityInhalationMists }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">皮膚腐食性／刺激性</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="skinCorrosionIrritation"
            @input="updateSkinCorrosionIrritation"
            name="skinCorrosionIrritation"
            label="皮膚腐食性／刺激性"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ skinCorrosionIrritation }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">
          眼に対する重篤な損傷性／眼刺激性
        </td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="seriousEyeDamageIrritation"
            @input="updateSeriousEyeDamageIrritation"
            name="seriousEyeDamageIrritation"
            label="眼に対する重篤な損傷性／眼刺激性"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ seriousEyeDamageIrritation }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">呼吸器感作性</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="respiratorySensitization"
            @input="updateRespiratorySensitization"
            name="respiratorySensitization"
            label="呼吸器感作性"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ respiratorySensitization }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">皮膚感作性</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="skinSensitization"
            @input="updateSkinSensitization"
            name="skinSensitization"
            label="皮膚感作性"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ skinSensitization }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">生殖細胞変異原性</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="germCellMutagenicity"
            @input="updateGermCellMutagenicity"
            name="germCellMutagenicity"
            label="生殖細胞変異原性"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ germCellMutagenicity }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">発がん性</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="carcinogenicity"
            @input="updateCarcinogenicity"
            name="carcinogenicity"
            label="発がん性"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ carcinogenicity }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">生殖毒性</td>
        <td>
          <v-combobox
            v-if="isEditing"
            :value="bindData(reproductiveToxicities)"
            @input="updateReproductiveToxicities($event)"
            name="reproductiveToxicity"
            label="生殖毒性"
            clearable
            chips
            deletable-chips
            multiple
            hint="1つの値を入力し終えたら、Enterを押して確定してください。"
          />
          <div v-else>
            <v-chip
              label
              small
              v-for="v in bindData(reproductiveToxicities)"
              class="mx-1 my-1"
            >
              <strong>{{ v }}</strong>
            </v-chip>
          </div>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">特定標的臓器毒性（単回暴露）</td>
        <td>
          <v-combobox
            v-if="isEditing"
            :value="bindData(specificTargetOrganToxicitySingleExposures)"
            @input="updateSpecificTargetOrganToxicitySingleExposures($event)"
            name="specificTargetOrganToxicitySingleExposures"
            label="特定標的臓器毒性（単回暴露）"
            clearable
            chips
            deletable-chips
            multiple
            hint="1つの値を入力し終えたら、Enterを押して確定してください。"
          />
          <div v-else>
            <v-chip
              label
              small
              v-for="v in bindData(specificTargetOrganToxicitySingleExposures)"
              class="mx-1 my-1"
            >
              <strong>{{ v }}</strong>
            </v-chip>
          </div>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">特定標的臓器毒性（反復暴露）</td>
        <td>
          <v-combobox
            v-if="isEditing"
            :value="bindData(specificTargetOrganToxicityRepeatedExposures)"
            @input="updateSpecificTargetOrganToxicityRepeatedExposures($event)"
            name="specificTargetOrganToxicityRepeatedExposures"
            label="特定標的臓器毒性（反復暴露）"
            clearable
            chips
            deletable-chips
            multiple
            hint="1つの値を入力し終えたら、Enterを押して確定してください。"
          />
          <div v-else>
            <v-chip
              label
              small
              v-for="v in bindData(
                specificTargetOrganToxicityRepeatedExposures
              )"
              class="mx-1 my-1"
            >
              <strong>{{ v }}</strong>
            </v-chip>
          </div>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">誤えん有害性</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="aspirationHazard"
            @input="updateAspirationHazard"
            name="aspirationHazard"
            label="誤えん有害性"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ aspirationHazard }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">水生環境有害性　短期（急性）</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="hazardousToTheAquaticEnvironmentAcute"
            @input="updateHazardousToTheAquaticEnvironmentAcute"
            name="hazardousToTheAquaticEnvironmentAcute"
            label="水生環境有害性　短期（急性）"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ hazardousToTheAquaticEnvironmentAcute }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">水生環境有害性　長期（慢性）</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="hazardousToTheAquaticEnvironmentLongTerm"
            @input="updateHazardousToTheAquaticEnvironmentLongTerm"
            name="hazardousToTheAquaticEnvironmentLongTerm"
            label="水生環境有害性　長期（慢性）"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ hazardousToTheAquaticEnvironmentLongTerm }}
          </span>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">オゾン層への有害性</td>
        <td>
          <v-text-field
            v-if="isEditing"
            :value="hazardousToTheOzoneLayer"
            @input="updateHazardousToTheOzoneLayer"
            name="hazardousToTheOzoneLayer"
            label="オゾン層への有害性"
            type="text"
            :hint="hint"
          />
          <span v-else>
            {{ hazardousToTheOzoneLayer }}
          </span>
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { PropType } from 'vue';

export interface ReproductiveToxicity {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface ToxicitySingleExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface ToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

defineProps({
  explosives: {
    type: String,
    required: true,
    default: '',
  },
  flammableGases: {
    type: String,
    required: true,
    default: '',
  },
  aerosols: {
    type: String,
    required: true,
    default: '',
  },
  oxidizingGases: {
    type: String,
    required: true,
    default: '',
  },
  gasesUnderPressure: {
    type: String,
    required: true,
    default: '',
  },
  flammableLiquids: {
    type: String,
    required: true,
    default: '',
  },
  flammableSolids: {
    type: String,
    required: true,
    default: '',
  },
  selfReactive: {
    type: String,
    required: true,
    default: '',
  },
  pyrophoricLiquids: {
    type: String,
    required: true,
    default: '',
  },
  pyrophoricSolids: {
    type: String,
    required: true,
    default: '',
  },
  selfHeating: {
    type: String,
    required: true,
    default: '',
  },
  substancesAndMixtures: {
    type: String,
    required: true,
    default: '',
  },
  oxidizingLiquids: {
    type: String,
    required: true,
    default: '',
  },
  oxidizingSolids: {
    type: String,
    required: true,
    default: '',
  },
  organicPeroxides: {
    type: String,
    required: true,
    default: '',
  },
  corrosiveToMetals: {
    type: String,
    required: true,
    default: '',
  },
  desensitizedExplosives: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityOral: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityDermal: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityInhalationGases: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityInhalationVapours: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityInhalationDusts: {
    type: String,
    required: true,
    default: '',
  },
  acuteToxicityInhalationMists: {
    type: String,
    required: true,
    default: '',
  },
  skinCorrosionIrritation: {
    type: String,
    required: true,
    default: '',
  },
  seriousEyeDamageIrritation: {
    type: String,
    required: true,
    default: '',
  },
  respiratorySensitization: {
    type: String,
    required: true,
    default: '',
  },
  skinSensitization: {
    type: String,
    required: true,
    default: '',
  },
  germCellMutagenicity: {
    type: String,
    required: true,
    default: '',
  },
  carcinogenicity: {
    type: String,
    required: true,
    default: '',
  },
  reproductiveToxicities: {
    type: Array as PropType<Array<ReproductiveToxicity>>,
    required: true,
    default: () => [],
  },
  specificTargetOrganToxicitySingleExposures: {
    type: Array as PropType<Array<ToxicitySingleExposure>>,
    required: true,
    default: () => [],
  },
  specificTargetOrganToxicityRepeatedExposures: {
    type: Array as PropType<Array<ToxicityRepeatedExposure>>,
    required: true,
    default: () => [],
  },
  aspirationHazard: {
    type: String,
    required: true,
    default: '',
  },
  hazardousToTheAquaticEnvironmentAcute: {
    type: String,
    required: true,
    default: '',
  },
  hazardousToTheAquaticEnvironmentLongTerm: {
    type: String,
    required: true,
    default: '',
  },
  hazardousToTheOzoneLayer: {
    type: String,
    required: true,
    default: '',
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const hint = '|(半角バーティカルバー)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:explosives', data: string): void;
  (e: 'update:flammableGases', data: string): void;
  (e: 'update:aerosols', data: string): void;
  (e: 'update:oxidizingGases', data: string): void;
  (e: 'update:gasesUnderPressure', data: string): void;
  (e: 'update:flammableLiquids', data: string): void;
  (e: 'update:flammableSolids', data: string): void;
  (e: 'update:selfReactive', data: string): void;
  (e: 'update:pyrophoricLiquids', data: string): void;
  (e: 'update:pyrophoricSolids', data: string): void;
  (e: 'update:selfHeating', data: string): void;
  (e: 'update:substancesAndMixtures', data: string): void;
  (e: 'update:oxidizingLiquids', data: string): void;
  (e: 'update:oxidizingSolids', data: string): void;
  (e: 'update:organicPeroxides', data: string): void;
  (e: 'update:corrosiveToMetals', data: string): void;
  (e: 'update:desensitizedExplosives', data: string): void;
  (e: 'update:acuteToxicityOral', data: string): void;
  (e: 'update:acuteToxicityDermal', data: string): void;
  (e: 'update:acuteToxicityInhalationGases', data: string): void;
  (e: 'update:acuteToxicityInhalationVapours', data: string): void;
  (e: 'update:acuteToxicityInhalationDusts', data: string): void;
  (e: 'update:acuteToxicityInhalationMists', data: string): void;
  (e: 'update:skinCorrosionIrritation', data: string): void;
  (e: 'update:seriousEyeDamageIrritation', data: string): void;
  (e: 'update:respiratorySensitization', data: string): void;
  (e: 'update:skinSensitization', data: string): void;
  (e: 'update:germCellMutagenicity', data: string): void;
  (e: 'update:carcinogenicity', data: string): void;
  (e: 'update:reproductiveToxicities', data: Array<ReproductiveToxicity>): void;
  (
    e: 'update:specificTargetOrganToxicitySingleExposures',
    data: Array<ToxicitySingleExposure>
  ): void;
  (
    e: 'update:specificTargetOrganToxicityRepeatedExposures',
    data: Array<ToxicityRepeatedExposure>
  ): void;
  (e: 'update:aspirationHazard', data: string): void;
  (e: 'update:hazardousToTheAquaticEnvironmentAcute', data: string): void;
  (e: 'update:hazardousToTheAquaticEnvironmentLongTerm', data: string): void;
  (e: 'update:hazardousToTheOzoneLayer', data: string): void;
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
const updateAcuteToxicityInhalationDusts = (e: string) => {
  emits('update:acuteToxicityInhalationDusts', e);
};
const updateAcuteToxicityInhalationMists = (e: string) => {
  emits('update:acuteToxicityInhalationMists', e);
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

const bindData = (
  dataList: Array<
    ReproductiveToxicity | ToxicitySingleExposure | ToxicityRepeatedExposure
  >
): Array<string> => {
  return dataList.map(
    (
      x:
        | ReproductiveToxicity
        | ToxicitySingleExposure
        | ToxicityRepeatedExposure
    ) => {
      return x.text;
    }
  );
};

const updateReproductiveToxicities = (e: Array<string>) => {
  const emitData: Array<ReproductiveToxicity> = e.map((text: string) => {
    return {
      id: 0,
      sds_id: '',
      text: text,
      created_at: '',
      updated_at: '',
      deleted_at: '',
    };
  });
  emits('update:reproductiveToxicities', emitData);
};

const updateSpecificTargetOrganToxicitySingleExposures = (e: Array<string>) => {
  const emitData: Array<ToxicitySingleExposure> = e.map((text: string) => {
    return {
      id: 0,
      sds_id: '',
      text: text,
      created_at: '',
      updated_at: '',
      deleted_at: '',
    };
  });
  emits('update:specificTargetOrganToxicitySingleExposures', emitData);
};

const updateSpecificTargetOrganToxicityRepeatedExposures = (
  e: Array<string>
) => {
  const emitData: Array<ToxicityRepeatedExposure> = e.map((text: string) => {
    return {
      id: 0,
      sds_id: '',
      text: text,
      created_at: '',
      updated_at: '',
      deleted_at: '',
    };
  });
  emits('update:specificTargetOrganToxicityRepeatedExposures', emitData);
};
</script>
