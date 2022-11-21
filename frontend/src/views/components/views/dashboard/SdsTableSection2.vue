<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key) in data">
        <td
          class="content-item-title col-4"
          v-if="key == '19_Appearance_or_Physical_condition'"
        >
          物性
        </td>
        <td class="content-item-title col-4" v-if="key == '20_Flash_point'">
          引火点
        </td>
        <td class="content-item-title col-4" v-else-if="key == '21_UN_number'">
          UN番号
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '22_Update_date'"
        >
          作成日又は更新日
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '25_measurement_method'"
        >
          引火点（計測方式）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '26_Manufacturer_Supplier_email'"
        >
          引火点（計測方式）
        </td>
        <td class="content-item-title col-4" v-else-if="key == '27_Explosives'">
          爆発物
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="
            key == '28_Flammable gases （including chemically unstable gases）'
          "
        >
          可燃性ガス
        </td>
        <td class="content-item-title col-4" v-else-if="key == '29_Aerosols'">
          エアゾール
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '30_Oxidizing gases'"
        >
          酸化性ガス
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '31_Gases under pressure'"
        >
          高圧ガス
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '32_Flammable liquids'"
        >
          引火性液体
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '33_Flammable solids'"
        >
          可燃性固体
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '34_Self-reactive substances and mixtures'"
        >
          自己反応性化学品
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '35_Pyrophoric liquids'"
        >
          自然発火性液体
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '36_Pyrophoric solids'"
        >
          自然発火性固体
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '37_Self-heating substances and mixtures'"
        >
          自己発熱性化学品
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="
            key ==
            '38_Substances and mixtures which, in contact with water, emit flamm'
          "
        >
          水反応可燃性化学品
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '39_Oxidizing liquids'"
        >
          酸化性液体
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '40_Oxidizing solids'"
        >
          酸化性固体
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '41_Organic peroxides'"
        >
          有機過酸化物
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '42_Corrosive to metals'"
        >
          金属腐食性化学品
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '43_Desensitized explosives'"
        >
          鈍性化爆発物
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '44_Acute toxicity （Oral）'"
        >
          急性毒性（経口）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '45_Acute toxicity （Dermal）'"
        >
          急性毒性（経皮）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '46_Acute toxicity （Inhalation: Gases）'"
        >
          急性毒性（吸入：ガス）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '47_Acute toxicity （Inhalation: Vapours）'"
        >
          急性毒性（吸入：蒸気）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '48_Acute toxicity （Inhalation: Dusts and mists）'"
        >
          急性毒性（吸入：粉塵、ミスト）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '49_Skin corrosion/irritation'"
        >
          皮膚腐食性／刺激性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '50_Serious eye damage/eye irritation'"
        >
          眼に対する重篤な損傷性／眼刺激性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '51_Respiratory sensitization'"
        >
          呼吸器感作性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '52_Skin sensitization'"
        >
          皮膚感作性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '53_Germ cell mutagenicity'"
        >
          生殖細胞変異原性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '53_Germ cell mutagenicity'"
        >
          生殖細胞変異原性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '54_Carcinogenicity'"
        >
          発がん性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '55_Reproductive toxicity'"
        >
          生殖毒性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="
            key == '56_Specific target organ toxicity - Single exposure'
          "
        >
          特定標的臓器毒性（単回暴露）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="
            key == '57_Specific target organ toxicity - Repeated exposure'
          "
        >
          特定標的臓器毒性（反復暴露）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '58_Aspiration hazard'"
        >
          誤えん有害性
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '59_Hazardous to the aquatic environment （Acute）'"
        >
          水生環境有害性　短期（急性）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="
            key == '60_Hazardous to the aquatic environment （Long-term）'
          "
        >
          水生環境有害性　長期（慢性）
        </td>
        <td
          class="content-item-title col-4"
          v-else-if="key == '61_Hazardous to the ozone layer'"
        >
          オゾン層への有害性
        </td>
        <td class="content-item-title col-4" v-else>
          {{ data.key }}
        </td>
        <td>
          <div>{{ value.text }}</div>
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
export interface SdsDataDetail {
  text: string;
  section: number;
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
</script>
