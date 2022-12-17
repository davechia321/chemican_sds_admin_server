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
          <th class="text-left">作業締切（残日数）</th>
          <th></th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(item, index) in safetyDataSheets" :key="item.uuid">
          <td>
            {{ item.id }}
          </td>
          <td>
            <div
              class="primary--text text-decoration-underline"
              style="cursor: pointer"
              @click="downloadPdfData(item.uuid, item.company_id, item.name)"
            >
              <v-icon class="mr-3">mdi-file-document-outline</v-icon
              >{{ item.name }}
            </div>
          </td>
          <td class="text-center">
            {{
              item.assistant_logs.length ? item.assistant_logs[0].user.name : ''
            }}
          </td>
          <td>{{ formatToDate(item.created_at) }}</td>
          <td class="text-center">
            <v-chip
              small
              :text-color="chipTextColor(item.status_id)"
              :color="chipBackgroundColor(item.status_id)"
              >{{ StatusId.fromStatusId(item.status_id).adminText }}</v-chip
            >
          </td>
          <td>
            {{ formatToDate(item.created_at) }}
          </td>
          <td>
            <span :class="remainingDateWarning(item.created_at)">{{
              remainingDate(item.created_at)
            }}</span>
          </td>
          <td>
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
            <router-link
              v-else-if="item.status_id === StatusId.ASSISTANT_CHECKING.value"
              :to="{ name: 'adminSdsUpload', params: { fileUuid: item.uuid } }"
              ><v-btn color="primary" class="mx-3 white--text"
                >作業を再開する</v-btn
              ></router-link
            >
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { PropType } from 'vue';

import { StatusId } from '@/lib/enum';
import {
  formatToDate,
  remainingDate,
  remainingDateWarning,
} from '@/lib/formatter';

export interface CompanySds {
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
  assistant_logs: Array<CompanySdsIndexResponseUnitAssistantLog>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface CompanySdsIndexResponseUnitAssistantLog {
  id: number;
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user: CompanySdsIndexResponseUnitAssistantLogUser;
}

export interface CompanySdsIndexResponseUnitAssistantLogUser {
  uuid: string;
  name: string;
  email: string;
}

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<CompanySds>>,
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
    data?: CompanySds
  ): void;
  (e: 'downloadSds', sdsId: string, companyId: string, fileName: string): void;
}

const emits = defineEmits<{
  (
    e: 'startOfWork',
    id: number,
    uuid: string,
    name: string,
    remainingDate,
    data: CompanySds
  );
  (e: 'downloadSds', sdsId: string, companyId: string, fileName: string);
}>();

const startOfWork = (
  id: number,
  uuid: string,
  name: string,
  remainingDate: string,
  data: CompanySds
): void => {
  emits('startOfWork', id, uuid, name, remainingDate, data);
};

const downloadPdfData = (
  sdsId: string,
  companyId: string,
  fileName: string
): void => {
  emits('downloadSds', sdsId, companyId, fileName);
};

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
