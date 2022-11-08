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
          <th class="text-left">最終更新日</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="item in safetyDataSheets" :key="item.id">
          <td>
            <v-checkbox v-model="item.check"> </v-checkbox>
          </td>
          <td>
            <v-icon @click.stop="$emit('showSdsDetail', item)"
              >mdi-file-document-outline</v-icon
            >
          </td>
          <td @click="$emit('showPdf', item)">{{ item.pdfName }}</td>
          <td @click="$emit('showPdf', item)">{{ item.productName }}</td>
          <td @click="$emit('showPdf', item)">{{ item.companyName }}</td>
          <td @click="$emit('showPdf', item)">
            {{ formatToDate(item.updatedAt) }}
            <v-chip label class="date-orber-chip">{{
              overageWarning(item.updatedAt)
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

import { formatToDate } from '@/lib/formatter';

export interface CompanyFile {
  check?: boolean;
  id: string;
  sdsName: string;
  pdfName: string;
  productName: string;
  companyName: string;
  updatedAt: string;
  fileName?: string;
  details?: Array<CompanyFileDetail>;
}

export interface CompanyFileDetail {
  title: string;
  items?: Array<CompanyFileDetailItem>;
}
export interface CompanyFileDetailItem {
  type: string;
  title: string;
  text: string;
}

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<CompanyFile>>,
    default: [
      {
        id: 'id0001',
        sdsName: '5146846548465',
        pdfName: 'dagawie3ahrop',
        productName: '高純度アンモニアガス',
        companyName: '◯◯◯株式会社',
        updatedAt: '2022-10-03T06:40:48.580289',
        fileName: '/sample_edit.pdf',
        check: false,
        details: [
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

const overageWarning = (updatedAt: string): string => {
  return new Date().getTime() - DateTime.fromISO(updatedAt) > 157680000 * 1000
    ? '5年経過'
    : '';
};
</script>
