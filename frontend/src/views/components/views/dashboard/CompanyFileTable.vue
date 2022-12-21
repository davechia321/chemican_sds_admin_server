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
  data: Array<any>;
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
  sds_section2_ghs: SdsSection2Ghs;
  sds_section2_ghs_reproductive_toxicities: Array<SdsSection2GhsReproductiveToxicity>;
  sds_section2_ghs_toxicity_single_exposure: Array<SdsSection2GhsToxicitySingleExposure>;
  sds_section2_ghs_toxicity_repeated_exposure: Array<SdsSection2GhsToxicityRepeatedExposure>;
  sds_products: Array<SdsProduct>;
}

export interface SdsSection2Ghs {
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
        data: [
          {
            title: '1.化学物質等及び会社情報',
            items: [
              { type: 'text', title: '商品名・製品名', text: 'XXXXX商品' },
              { type: 'text', title: '製造会社名', text: '◯◯◯◯◯会社' },
              {
                type: 'text',
                title: '製造会社住所',
                text: 'じゅうしょ住所じゅうしょ',
              },
              {
                type: 'label',
                title: 'GHSラベル',
                text: 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAABHNCSVQICAgIfAhkiAAAAAlwSFlzAAAApgAAAKYB3X3/OAAAABl0RVh0U29mdHdhcmUAd3d3Lmlua3NjYXBlLm9yZ5vuPBoAAANCSURBVEiJtZZPbBtFFMZ/M7ubXdtdb1xSFyeilBapySVU8h8OoFaooFSqiihIVIpQBKci6KEg9Q6H9kovIHoCIVQJJCKE1ENFjnAgcaSGC6rEnxBwA04Tx43t2FnvDAfjkNibxgHxnWb2e/u992bee7tCa00YFsffekFY+nUzFtjW0LrvjRXrCDIAaPLlW0nHL0SsZtVoaF98mLrx3pdhOqLtYPHChahZcYYO7KvPFxvRl5XPp1sN3adWiD1ZAqD6XYK1b/dvE5IWryTt2udLFedwc1+9kLp+vbbpoDh+6TklxBeAi9TL0taeWpdmZzQDry0AcO+jQ12RyohqqoYoo8RDwJrU+qXkjWtfi8Xxt58BdQuwQs9qC/afLwCw8tnQbqYAPsgxE1S6F3EAIXux2oQFKm0ihMsOF71dHYx+f3NND68ghCu1YIoePPQN1pGRABkJ6Bus96CutRZMydTl+TvuiRW1m3n0eDl0vRPcEysqdXn+jsQPsrHMquGeXEaY4Yk4wxWcY5V/9scqOMOVUFthatyTy8QyqwZ+kDURKoMWxNKr2EeqVKcTNOajqKoBgOE28U4tdQl5p5bwCw7BWquaZSzAPlwjlithJtp3pTImSqQRrb2Z8PHGigD4RZuNX6JYj6wj7O4TFLbCO/Mn/m8R+h6rYSUb3ekokRY6f/YukArN979jcW+V/S8g0eT/N3VN3kTqWbQ428m9/8k0P/1aIhF36PccEl6EhOcAUCrXKZXXWS3XKd2vc/TRBG9O5ELC17MmWubD2nKhUKZa26Ba2+D3P+4/MNCFwg59oWVeYhkzgN/JDR8deKBoD7Y+ljEjGZ0sosXVTvbc6RHirr2reNy1OXd6pJsQ+gqjk8VWFYmHrwBzW/n+uMPFiRwHB2I7ih8ciHFxIkd/3Omk5tCDV1t+2nNu5sxxpDFNx+huNhVT3/zMDz8usXC3ddaHBj1GHj/As08fwTS7Kt1HBTmyN29vdwAw+/wbwLVOJ3uAD1wi/dUH7Qei66PfyuRj4Ik9is+hglfbkbfR3cnZm7chlUWLdwmprtCohX4HUtlOcQjLYCu+fzGJH2QRKvP3UNz8bWk1qMxjGTOMThZ3kvgLI5AzFfo379UAAAAASUVORK5CYII=',
              },
            ],
          },
          {
            title: '2.危険有害性の要約',
            items: [
              { type: 'text', title: 'GHS分類', text: 'XXXXX' },
              { type: 'text', title: 'GHSラベル', text: '◯◯◯◯◯' },
              { type: 'text', title: 'GHSラベル', text: '◯◯◯◯◯' },
            ],
          },
        ],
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
