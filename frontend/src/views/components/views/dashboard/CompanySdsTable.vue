<template>
  <div>
    <v-data-table
      class="shades transparent"
      :headers="headers"
      :items="safetyDataSheets"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      @update:page="updatePage($event), fetchItems()"
      @update:items-per-page="updateItemsPerPage($event), fetchItems()"
      :footer-props="footerProps"
    >
      <template v-slot:header.check>
        <v-simple-checkbox
          :indeterminate="allSdsCheck"
          :value="allSdsCheck"
          @input="updateAllSdsCheck"
        />
      </template>
      <template v-slot:item.check="{ item, index }">
        <v-simple-checkbox
          :value="item.check"
          @input="updatesafetyDataSheets(index, $event)"
        />
      </template>
      <template v-slot:item.detail="{ item, index }">
        <v-icon
          class="mr-3"
          v-if="!item.deleted_at"
          @click.stop="emits('showSdsDetail', item, index)"
        >
          mdi-file-document-outline
        </v-icon>
        <v-tooltip top v-else>
          <template v-slot:activator="{ on, attrs }">
            <v-icon
              class="mr-3"
              color="error"
              v-bind="attrs"
              v-on="on"
              @click.stop="emits('showSdsDetail', item, index)"
            >
              mdi-file-document-remove-outline
            </v-icon>
          </template>
          <span>ユーザー側で削除済みのSDS</span>
        </v-tooltip>
      </template>
      <template v-slot:item.name="{ item }">
        <div @click="emits('showPdf', item)" class="sds-list-pdf-name">
          <v-icon>mdi-file-pdf-box</v-icon>
          <span>
            {{ omitString(item.name, 20) }}
          </span>
        </div>
      </template>
      <template v-slot:item.uuid="{ item }">
        <v-chip
          label
          class="date-orber-chip mx-1"
          x-small
          v-for="product in item.sds_products.slice(0, 3)"
        >
          {{ omitString(product.name, 10) }}
        </v-chip>
        <v-chip
          label
          class="date-orber-chip mx-1"
          x-small
          v-if="item.sds_products.length >= 4"
        >
          +{{ item.sds_products.length - 3 }}件
        </v-chip>
      </template>
      <template v-slot:item.company_name="{ item }">
        <span>
          {{ omitString(item.company_name, 10) }}
        </span>
      </template>
      <template v-slot:item.status_id="{ item }">
        <div>
          {{ StatusId.fromStatusId(item.status_id).text }}
        </div>
      </template>
      <template v-slot:item.revised_at="{ item }">
        <div>
          {{ formatToDate(item.revised_at) }}
          <v-chip
            label
            class="date-orber-chip"
            v-if="!!overageWarning(item.revised_at)"
          >
            {{ overageWarning(item.revised_at) }}
          </v-chip>
        </div>
      </template>
      <template v-slot:item.created_at="{ item }">
        <div>
          {{ formatToDate(item.created_at) }}
        </div>
      </template>
      <template v-slot:footer.page-text>
        <v-select
          label="ページ選択"
          :items="pageSelectItems"
          :value="page"
          @input="updatePage"
        />
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { PropType, computed } from 'vue';
import { FormItem } from '@/interfaces/lib/model';

import { StatusId } from '@/lib/enum';
import { formatToDate, omitString } from '@/lib/formatter';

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
  sds_section8_list: Array<SdsSection8>;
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
  signal_words: string;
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
export interface SdsSection8 {
  id: number;
  sds_id: string;
  skin_protection: string;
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
  sds_section8_acgih_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: string;
    sds_section3_cas_id: string;
    category: string;
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_acgih_id: string;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_acgih_material_id: string;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
  sds_section8_jsoh_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: string;
    sds_section3_cas_id: string;
    category_concentration: string;
    category_dust: string;
    category_dust_respirable: string;
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_jsoh_id: string;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_jsoh_material_id: string;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
  }>;
  sds_section8_dnel_dmel_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: string;
    sds_section3_cas_id: string;
    category_user: string;
    category_term: string;
    category_dust_route: string;
    category_measurement: string;
    ppm: string;
    amount: string;
    other: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_dnel_dmel_id: string;
      material_name: string;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_dnel_dmel_material_id: string;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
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

export interface SelectSdsItems {
  items: Array<CompanySds>;
  value: boolean;
}
export interface SelectSdsItem {
  item: CompanySds;
  value: boolean;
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
  total: {
    type: Number,
    default: 1,
  },
  allSdsCheck: {
    type: Boolean,
    default: false,
  },
  pdfBlob: {
    default: null,
  },
  page: {
    type: Number,
    default: 1,
  },
  itemsPerPage: {
    type: Number,
    default: 50,
  },
  isLoading: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'showSdsDetail', item: CompanySds, index: number): void;
  (e: 'showPdf', item: CompanySds);
  (e: 'itemSelected', event: SelectSdsItem): void;
  (e: 'update:safetyDataSheets', event: Array<CompanySds>): void;
  (e: 'update:allSdsCheck', event: boolean): void;
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchItems'): void;
}>();

const updatesafetyDataSheets = (index: number, e: boolean) => {
  const data = [...props.safetyDataSheets];
  data[index].check = e;

  emits('update:safetyDataSheets', data);
};

const updatePage = (e: number) => {
  emits('update:page', e);
};

const updateItemsPerPage = (e: number) => {
  emits('update:itemsPerPage', e);
};

const updateAllSdsCheck = (e: boolean) => {
  emits('update:allSdsCheck', e);
};

const fetchItems = () => {
  emits('fetchItems');
};

const headers = [
  { text: '', value: 'check', sortable: false, width: '30px' },
  { text: '詳細', value: 'detail', sortable: false, width: '30px' },
  { text: 'PDF名', value: 'name', sortable: false, width: '200px' },
  { text: '製品名', value: 'uuid', sortable: false, width: '280px' },
  { text: '発行企業', value: 'company_name', sortable: false, width: '200px' },
  { text: 'ステータス', value: 'status_id', sortable: false, width: '120px' },
  { text: 'SDS改訂日', value: 'revised_at', sortable: false, width: '140px' },
  {
    text: 'PDFアップロード日',
    value: 'created_at',
    sortable: false,
    width: '140px',
  },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': '行/ページ:',
};

const overageWarning = (reviseDate: string | undefined): string => {
  if (!reviseDate) {
    return '';
  }

  return new Date().getTime() - DateTime.fromISO(reviseDate) > 157680000 * 1000
    ? '5年経過'
    : '';
};

const pageSelectItems = computed((): Array<FormItem> => {
  return [...Array(Math.ceil(props.total / props.itemsPerPage)).keys()].map(
    (i) => {
      return {
        value: i + 1,
        text: `${i + 1} / ${Math.ceil(
          props.total / props.itemsPerPage
        )} (全${props.total.toLocaleString()}件中)`,
      };
    }
  );
});
</script>
