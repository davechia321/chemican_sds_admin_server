<template>
  <div>
    <v-pagination
      :length="pageLength"
      :value="page"
      @input="$emit('update:page', $event)"
    />

    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left sds-list-checkbox">
            <v-checkbox
              @change="$emit('update:allSdsCheck', !!$event)"
              :indeterminate="allSdsCheck"
              :value="allSdsCheck"
            >
            </v-checkbox>
          </th>
          <th class="text-left">詳細</th>
          <th class="text-left">PDF名</th>
          <th class="text-left">製品名</th>
          <th class="text-left">発行企業</th>
          <th class="text-left">ステータス</th>
          <th class="text-left">最終更新日</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(item, index) in safetyDataSheets" :key="item.uuid">
          <td>
            <v-checkbox v-model="item.check"> </v-checkbox>
          </td>
          <td>
            <v-icon @click.stop="$emit('showSdsDetail', item, index)"
              >mdi-file-document-outline</v-icon
            >
          </td>
          <td @click="$emit('showPdf', item)">{{ item.name }}</td>
          <td @click="$emit('showPdf', item)">{{ `製品名: ${item.uuid}` }}</td>
          <td @click="$emit('showPdf', item)">{{ item.company_name }}</td>
          <td @click="$emit('showPdf', item)">
            {{ StatusId.fromStatusId(item.status_id).text }}
          </td>
          <td @click="$emit('showPdf', item)">
            {{ revisedAt(item.revised_at) }}
            <v-chip label class="date-orber-chip">{{
              overageWarning(item.revised_at)
            }}</v-chip>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { PropType } from 'vue';

import { StatusId } from '@/lib/enum';
import { formatToDate } from '@/lib/formatter';

export interface CompanySds {
  id: number;
  uuid: string;
  name: string;
  company_name: string;
  note: string;
  status_id: number;
  timestamp: number;
  updated_by: string;
  file_id: string;
  company_id: string;
  published_at: string | null;
  revised_at: string | null;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
  check?: boolean;
  sds_section2_ghs: {
    id: number;
    sds_id: string;
    explosives: string;
    flammableGases: string;
    aerosols: string;
    oxidizingGases: string;
    gasesUnderPressure: string;
    flammableLiquids: string;
    flammableSolids: string;
    selfReactive: string;
    pyrophoricLiquids: string;
    pyrophoricSolids: string;
    selfHeating: string;
    substancesAndMixtures: string;
    oxidizingLiquids: string;
    oxidizingSolids: string;
    organicPeroxides: string;
    corrosiveToMetals: string;
    desensitizedExplosives: string;
    acuteToxicityOral: string;
    acuteToxicityDermal: string;
    acuteToxicityInhalationGases: string;
    acuteToxicityInhalationVapours: string;
    acuteToxicityInhalationDusts: string;
    acuteToxicityInhalationMists: string;
    skinCorrosionIrritation: string;
    seriousEyeDamageIrritation: string;
    respiratorySensitization: string;
    skinSensitization: string;
    germCellMutagenicity: string;
    carcinogenicity: string;
    aspirationHazard: string;
    hazardousToTheAquaticEnvironmentAcute: string;
    hazardousToTheAquaticEnvironmentLongTerm: string;
    hazardousToTheOzoneLayer: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
  sds_section2_label: SdsSection2Label;
  sds_section2_ghs_reproductive_toxicities: Array<SdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposures: Array<SdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposures: Array<SdsSection2GhsToxicityRepeatedExposure>;
  sds_section14: {
    id: number;
    sds_id: string;
    un_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
  sds_products: Array<SdsProduct>;
}

export interface SdsSection2Label {
  id: number;
  sds_id: string;
  bomb: boolean;
  fire: boolean;
  fire_circle: boolean;
  gas: boolean;
  toxic: boolean;
  corrosion: boolean;
  exclamation: boolean;
  health: boolean;
  environment: boolean;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2GhsReproductiveToxicity {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2GhsToxicitySingleExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection2GhsToxicityRepeatedExposure {
  id: number;
  sds_id: string;
  text: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section3_list: Array<SdsSection3>;
  sds_section1_manufacturers: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    name: string;
    address: string;
    phone: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section1_importers: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    name: string;
    address: string;
    phone: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section9_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    condition: string;
    flash_point: string;
    physical_condition: string;
    form: string;
    measurement_method: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3 {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  sds_id: string;
  sds_product_id: string;
  sds_section3_cas_list: Array<SdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3Cas {
  id: number;
  cas_number: string;
  sds_id: string;
  sds_section3_id: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsDetail {
  title: string;
  items?: Array<CompanySdsDetailItem>;
}
export interface CompanySdsDetailItem {
  type: string;
  title: string;
  text: string;
}

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<CompanySds>>,
    default: [
      {
        id: 1,
        uuid: '5bcee672-8a7b-4c69-8929-7d7653adfa59',
        name: 'ethanol.pdf',
        note: 'メモ',
        timestamp: 1560000000,
        status_id: 10000,
        company_id: '9b0186d2-26fc-4dc8-833d-14904d31610e',
        user_id: '09c94b5b-feb4-430f-b1e5-aa18c7587e17',
        file_id: '5bcee672-8a7b-4c69-8929-7d7653adfa59',
        check: false,
        published_at: '2022-10-03',
        revised_at: '2022-10-03',
        created_at: '2022-10-03T06:40:48.580289',
        updated_at: '2022-10-03T06:40:48.580289',
        deleted_at: null,
        company_name: '株式会社架空',
      },
    ],
  },
  allSdsCheck: {
    type: Boolean,
    default: false,
  },
  pdfBlob: {
    default: null,
  },
  pageLength: {
    type: Number,
    default: 1,
  },
  page: {
    type: Number,
    default: 1,
  },
});

const revisedAt = (reviseDate: string | undefined): string => {
  if (!reviseDate) {
    return '';
  }

  return formatToDate(reviseDate);
};

const overageWarning = (reviseDate: string | undefined): string => {
  if (!reviseDate) {
    return '';
  }

  return new Date().getTime() - DateTime.fromISO(reviseDate) > 157680000 * 1000
    ? '5年経過'
    : '';
};
</script>
