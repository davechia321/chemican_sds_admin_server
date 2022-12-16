<template>
  <div>
    <v-data-table
      class="shades transparent"
      :headers="headers"
      :items="safetyDataSheets"
    >
      <template v-slot:item.name="{ item }">
        <div
          class="primary--text text-decoration-underline"
          style="cursor: pointer"
          @click="downloadPdfData(item.name, item.company_id, item.uuid)"
        >
          <v-icon class="mr-3">mdi-file-document-outline</v-icon>{{ item.name }}
        </div>
      </template>
      <template v-slot:item.assistant_name="{ item }">
        <v-chip small text-color="red" color="#F2D9D9">未定</v-chip>
      </template>
      <template v-slot:item.created_at="{ item }">
        {{ formatToDate(item.created_at) }}
      </template>
      <template v-slot:item.status_id="{ item }">
        <v-chip
          small
          :text-color="chipTextColor(item.status_id)"
          :color="chipBackgroundColor(item.status_id)"
          >{{ StatusId.fromStatusId(item.status_id).adminText }}</v-chip
        >
      </template>
      <template v-slot:item.remaining_date="{ item }">
        <span :class="remainingDateWarning(item.created_at)">{{
          remainingDate(item.created_at)
        }}</span>
      </template>
      <template v-slot:item.start_of_work="{ item }">
        <v-btn
          v-if="item.status_id === StatusId.ANALIZED.value"
          outlined
          color="primary"
          class="mx-3"
          @click="
            startOfWork(
              item.id,
              item.uuid,
              item.name,
              remainingDate(item.created_at),
              item
            )
          "
          >作業を開始する</v-btn
        >
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { PropType } from 'vue';

import { StatusId } from '@/lib/enum';
import { downloadPdfData } from '@/lib/fileDownload';
import {
  formatToDate,
  remainingDate,
  remainingDateWarning,
} from '@/lib/formatter';

export interface CompanyFile {
  uuid: string;
  id: number;
  country: string | null;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  user_id: string;
  timestamp: number;
  published_at: string;
  assistant_logs: Array<CompanyFileIndexResponseUnitAssistantLog>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanyFileIndexResponseUnitAssistantLog {
  id: number;
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user?: CompanyFileIndexResponseUnitAssistantLogUser;
}

export interface CompanyFileIndexResponseUnitAssistantLogUser {
  uuid: string;
  name: string;
  email: string;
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
});

interface Emits {
  (
    e: 'startOfWork',
    id?: number,
    uuid?: string,
    name?: string,
    remainingDate?: string,
    data?: CompanyFile
  ): void;
}
const emits = defineEmits<Emits>();
const startOfWork = (
  id?: number,
  uuid?: string,
  name?: string,
  remainingDate?: string,
  data?: CompanyFile
): void => {
  emits('startOfWork', id, uuid, name, remainingDate, data);
};

const headers = [
  { text: 'ID', value: 'id' },
  { text: 'PDF名', value: 'name' },
  { text: '担当者名', value: 'assistant_name' },
  { text: 'PDFアップロード日', value: 'created_at' },
  { text: 'ステータス', value: 'status_id' },
  { text: '作業締切（残日数）', value: 'remaining_date' },
  { text: '', value: 'start_of_work' },
];

const chipTextColor = (statusId: number): string => {
  switch (statusId) {
    case StatusId.PROCESSED.value:
      return 'primary';
    case StatusId.ASSISTANT_CHECKING.value:
      return 'black';
    case StatusId.ANALIZED.value:
      return 'red';
    default:
      return 'black';
  }
};

const chipBackgroundColor = (statusId: number): string => {
  switch (statusId) {
    case StatusId.PROCESSED.value:
      return '#AED2C8';
    case StatusId.ASSISTANT_CHECKING.value:
      return '#FFE588';
    case StatusId.ANALIZED.value:
      return '#F2D9D9';
    default:
      return 'white';
  }
};
</script>
