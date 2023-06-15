<template>
  <div class="col sds-list-table">
    <v-card class="mt-2" color="secondary" outlined width="100%">
      <v-card-text>
        <div class="text-body1 text-left my-2">
          <v-icon large color="black">mdi-information</v-icon>
          データ登録について
        </div>
        <div v-if="!!sds.uuid" class="ma-5">
          <div>ID：{{ sds.id }}</div>
          <div>
            PDF名：<span
              class="primary--text text-decoration-underline"
              style="cursor: pointer"
              @click="downloadSds(sds.uuid, sds.company_id, sds.name)"
              ><v-icon class="mr-3">mdi-file-document-outline</v-icon
              >{{ sds.name }}</span
            >
          </div>
          <div>
            ダブルチェック担当者名：
            <span>
              {{
                sds.assistant_log_cross_checks.map((x) => x.user.name).join('/')
              }}
            </span>
          </div>
          <div>
            ステータス：{{ StatusId.fromStatusId(sds.status_id).adminText }}
          </div>
          <div>
            作業開始日：{{
              formatToDate(sds.assistant_log_cross_checks[0].started_at)
            }}
          </div>
          <div>
            作業締切：<span :class="remainingDateWarning(sds.created_at)">{{
              remainingDate(sds.created_at)
            }}</span>
          </div>
        </div>
      </v-card-text>
      <v-card-text
        ><p class="font-weight-bold">過去のダブルチェックコメント</p>
        <table>
          <thead>
            <tr>
              <th class="text-left" style="width: 150px">日時</th>
              <th v-if="readIsAdmin(store)" class="text-left" style="width: 150px">名前</th>
              <th class="text-left" style="width: 500px">コメント</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="crossCheckComment in crossCheckComments" :key="crossCheckComment.id">
              <td>{{ formatToDate(crossCheckComment.created_at) }}</td>
              <td v-if="readIsAdmin(store)">{{ crossCheckComment.user.name }}</td>
              <td v-html="formatToHtml(crossCheckComment.comment)"></td>
            </tr>
          </tbody>
        </table>
      </v-card-text>
    </v-card>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';

import { StatusId } from '@/lib/enum';
import {
  formatToDate,
  remainingDate,
  remainingDateWarning,
  formatToHtml
} from '@/lib/formatter';
import { readIsAdmin } from '@/store/main/getters';
import { store } from '@/store/index';

export interface Sds {
  id: number;
  uuid: string;
  name: string;
  note: string;
  status_id: number;
  timestamp: number;
  updated_by: string;
  company_id: string;
  published_at: string | null;
  revised_at: string | null;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
  check?: boolean;
  sds_section8_list: Array<{
    id: number;
    sds_id: string;
    skin_protection: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section14: {
    id: number;
    sds_id: string;
    un_number: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
  sds_products: Array<{
    id: number;
    name: string;
    sds_id: string;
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
    sds_section2_label: {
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
    };
    sds_section2_ghs_reproductive_toxicities: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_single_exposures: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section2_ghs_toxicity_repeated_exposures: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      text: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section3_list: Array<{
      id: number;
      material_name: string;
      concentration: string;
      encs_number: string;
      ishl_number: string;
      concentration_inequarity_sign_min: string;
      concentration_inequarity_sign_max: string;
      concentration_unit: string;
      concentration_min: number | null;
      concentration_max: number | null;
      sds_id: string;
      sds_product_id: number;
      sds_section3_cas_list: Array<{
        id: number;
        cas_number: string;
        sds_id: string;
        sds_section3_id: number;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section1_manufacturers: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      name: string;
      address: string;
      phone: string;
      email: string;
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
      email: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    sds_section8_acgih_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      category: string;
      ppm: number;
      amount: number;
      other: string;
      concentration_unit: string;
      amount_unit: string;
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
      sds_product_id: number;
      category_concentration: string;
      category_dust: string;
      category_dust_respirable: string;
      ppm: number;
      amount: number;
      other: string;
      concentration_unit: string;
      amount_unit: string;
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
      sds_product_id: number;
      category_user: string;
      category_term: string;
      category_dust_route: string;
      category_measurement: string;
      ppm: number;
      amount: number;
      other: string;
      concentration_unit: string;
      amount_unit: string;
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
    sds_section15_list: Array<{
      id: number;
      sds_id: string;
      sds_product_id: number;
      law: string;
      regulation1: string;
      regulation2: string;
      regulation3: string;
      regulation4: string;
      regulation5: string;
      applicable: boolean;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      material_list: Array<{
        id: number;
        sds_id: string;
        sds_section15_id: string;
        material_name: string;
        cas_list: Array<{
          id: number;
          sds_id: string;
          sds_section15_material_id: string;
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
  }>;
  assistant_logs: Array<{
    id: number;
    sds_id: string;
    user_id: string;
    started_at: string;
    ended_at: string;
    user: {
      name: string;
      email: string;
      uuid: string;
    };
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  assistant_log_cross_checks: Array<{
    id: number;
    sds_id: string;
    user_id: string;
    started_at: string;
    ended_at: string;
    user: {
      name: string;
      email: string;
      uuid: string;
    };
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
}

defineProps({
  isUpdating: {
    type: Boolean,
    default: true,
  },
  sds: {
    type: Object as () => Sds,
    default: () => ({
      uuid: '',
      id: 0,
      country: '',
      name: '',
      note: '',
      company_id: '',
      status_id: 0,
      user_id: '',
      timestamp: 0,
      published_at: '',
      created_at: '',
      updated_at: '',
      deleted_at: '',
      assistant_logs: [],
      assistant_log_cross_checks: [],
    }),
  },
  crossCheckComments: {
    type: Array as () => Array<CrossCheckComment>,
    default: () => ([] as Array<CrossCheckComment>),
  },
});

const input = ref<null | HTMLInputElement>(null);

const emits = defineEmits<{
  (e: 'downloadSds', sdsId: string, companyId: string, fileName: string): void;
}>();

const downloadSds = (
  sdsId: string,
  companyId: string,
  filename: string
): void => {
  emits('downloadSds', sdsId, companyId, filename);
};

onMounted((): void => {
  input.value;
});
</script>
