<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left">ID</th>
          <th class="text-left">PDF名</th>
          <th class="text-left">担当者名</th>
          <th class="text-left">PDFアップロード日</th>
          <th class="text-left">ステータス</th>
          <th class="text-left">作業開始日</th>
          <th class="text-left">{{
            pageType === 'processing' ? '作業締切（残日数）' : '作業完了日'
          }}</th>
          <th></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(item, index) in safetyDataSheets" :key="item.uuid">
          <td>
            {{ item.id }}
          </td>
          <td>
            <v-icon class="mr-3">mdi-file-document-outline</v-icon
            >{{ item.name }}</td
          >
          <td class="text-center"
            ><v-chip
              v-if="item.user_name !== ''"
              small
              text-color="white"
              color="#047857"
              >{{ item.user_name }}</v-chip
            >
            <v-chip v-else small text-color="red" color="#F2D9D9">
              未定
            </v-chip>
          </td>
          <td>{{ publishedAt(item.published_at) }}</td>
          <td class="text-center">
            <v-chip
              v-if="item.status_id === 30000"
              small
              text-color="primary"
              color="#AED2C8"
              >{{ AdminStatusId.fromStatusId(item.status_id).text }}</v-chip
            >
            <v-chip
              v-else-if="item.status_id === 10000"
              small
              text-color="black"
              color="#FFE588"
              >{{ AdminStatusId.fromStatusId(item.status_id).text }}</v-chip
            >
            <v-chip
              v-else-if="item.status_id === 0"
              small
              text-color="red"
              color="#F2D9D9"
              >{{ AdminStatusId.fromStatusId(item.status_id).text }}</v-chip
            >
          </td>
          <td>
            {{ publishedAt(item.published_at) }}
            <v-chip label class="date-orber-chip">{{
              overageWarning(item.published_at)
            }}</v-chip>
          </td>
          <td
            ><span
              v-if="pageType === 'processing'"
              :class="remainingDateWarning(item.published_at)"
              >{{ remainingDate(item.published_at) }}</span
            >
            <span v-if="pageType === 'completed'">{{
              publishedAt(item.published_at)
            }}</span>
          </td>
          <td>
            <v-btn
              v-if="item.status_id === 0"
              outlined
              color="primary"
              class="mx-3"
              @click="
                startOfWork(
                  item.id,
                  item.name,
                  remainingDate(item.published_at)
                )
              "
              >作業を開始する</v-btn
            >
            <v-btn
              v-else-if="item.status_id === 10000"
              color="primary"
              class="mx-3 white--text"
              >作業を再開する</v-btn
            >
            <v-btn
              v-else-if="item.status_id === 30000"
              outlined
              color="primary"
              class="mx-3"
              >詳細を確認する</v-btn
            >
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { PropType } from 'vue';

import { AdminStatusId } from '@/lib/enum';
import { formatToDate } from '@/lib/formatter';

export interface CompanyFileSds {
  uuid: string;
  data: Array<any>;
  whole_text: string;
  company_name: string;
  product_name: string;
  file_id: string;
  company_id: string;
  created_at: string;
  deleted_at: string | null;
  updated_at: string;
}

export interface CompanyFile {
  uuid: string;
  id: string;
  country: string | null;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  user_id: string;
  user_name: string;
  check: boolean;
  timestamp: number;
  published_at: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<CompanyFile>>,
    default: [],
  },
  pageLength: {
    type: Number,
    default: 1,
  },
  page: {
    type: Number,
    default: 1,
  },
  pageType: {
    type: String,
    default: 'processing',
  },
});

interface Emits {
  (e: 'startOfWork', id?: string, name?: string, remainingDate?: string): void;
}
const emits = defineEmits<Emits>();
const startOfWork = (
  id?: string,
  name?: string,
  remainingDate?: string
): void => {
  emits('startOfWork', id, name, remainingDate);
};

const publishedAt = (publishDate: string | undefined): string => {
  if (!publishDate) {
    return '';
  }

  return formatToDate(publishDate);
};

const remainingDate = (dateTime: string | undefined): string => {
  if (!dateTime) {
    return '';
  }

  return (
    DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日') +
    `（残 ${parseInt(DateTime.fromISO(dateTime).diffNow('days').days)}日）`
  );
};

const remainingDateWarning = (dateTime: string | undefined): string => {
  if (!dateTime) {
    return '';
  }
  const remaining = parseInt(DateTime.fromISO(dateTime).diffNow('days').days);
  return remaining <= 3 ? 'red--text' : '';
};

const overageWarning = (publishDate: string | undefined): string => {
  if (!publishDate) {
    return '';
  }

  return new Date().getTime() - DateTime.fromISO(publishDate) > 157680000 * 1000
    ? '5年経過'
    : '';
};
</script>
