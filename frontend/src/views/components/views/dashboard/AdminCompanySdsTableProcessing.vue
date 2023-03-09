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
      <template v-slot:item.id="{ item }">
        {{ item.sds.id }}
      </template>
      <template v-slot:item.name="{ item }">
        <div
          class="primary--text text-decoration-underline"
          style="cursor: pointer"
          @click="
            emits(
              'downloadSds',
              item.sds.uuid,
              item.sds.company_id,
              item.sds.name
            )
          "
        >
          <v-icon class="mr-3" v-if="!item.sds.deleted_at">
            mdi-file-document-outline
          </v-icon>
          <v-tooltip top v-else>
            <template v-slot:activator="{ on, attrs }">
              <v-icon class="mr-3" color="error" v-bind="attrs" v-on="on">
                mdi-file-document-remove-outline
              </v-icon>
            </template>
            <span>ユーザー側で削除済みのSDS</span>
          </v-tooltip>
          {{ item.sds.name }}
        </div>
      </template>
      <template v-slot:item.assistant_name="{ item }">
        {{ item.user.name }}
      </template>
      <template v-slot:item.created_at="{ item }">
        {{ formatToDate(item.sds.created_at) }}
      </template>
      <template v-slot:item.status_id="{ item }">
        <v-chip
          small
          :text-color="chipTextColor(item.sds.status_id)"
          :color="chipBackgroundColor(item.sds.status_id)"
          >{{ StatusId.fromStatusId(item.sds.status_id).adminText }}</v-chip
        >
      </template>
      <template v-slot:item.started_at="{ item }">
        {{ formatToDate(item.started_at) }}
      </template>
      <template v-slot:item.remaining_date="{ item }">
        <span :class="remainingDateWarning(item.sds.created_at)">{{
          remainingDate(item.sds.created_at)
        }}</span>
      </template>
      <template v-slot:item.resuming_work="{ item }">
        <router-link
          :to="{ name: 'adminSdsUpload', params: { fileUuid: item.sds.uuid } }"
          ><v-btn color="primary" class="mx-3 white--text"
            >作業を再開する</v-btn
          ></router-link
        >
      </template>
      <template v-slot:item.skip="{ item }">
        <v-btn
          color="red"
          class="mx-3 white--text"
          @click="emits('skip', item.sds.uuid, item.id)"
          >スキップ</v-btn
        >
      </template>
      <template v-slot:footer.page-text>
        <v-select
          label="ページ選択"
          :items="pageSelectItems"
          :value="page"
          @input="updatePage"
          :suffix="`(全${total.toLocaleString()}件中)`"
        />
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { PropType, computed } from 'vue';
import { FormItem } from '@/interfaces/lib/model';

import { StatusId } from '@/lib/enum';
import {
  formatToDate,
  remainingDate,
  remainingDateWarning,
} from '@/lib/formatter';

export interface Sds {
  uuid: string;
  id: number;
  name: string;
  note: string;
  company_id: string;
  status_id: number;
  updated_by: string;
  timestamp: number;
  published_at: string;
  assistant_logs: Array<{
    id: number;
    file_id: string;
    user_id: string;
    started_at: string | null;
    ended_at: string | null;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
    user: {
      uuid: string;
      name: string;
      email: string;
    };
  }>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface AssistantLog {
  id: number;
  file_id: string;
  user_id: string;
  started_at: string | null;
  ended_at: string | null;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  user: {
    uuid: string;
    name: string;
    email: string;
  };
  sds: {
    uuid: string;
    id: number;
    name: string;
    note: string;
    company_id: string;
    status_id: number;
    updated_by: string;
    timestamp: number;
    published_at: string | null;
    revised_at: string | null;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
}

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<AssistantLog>>,
    default: [],
  },
  total: {
    type: Number,
    default: 1,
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
  (e: 'skip', uuid: string, assistantLogId: number): void;
  (e: 'downloadSds', sdsId: string, companyId: string, fileName: string): void;
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchItems'): void;
}>();

const updatePage = (e: number) => {
  emits('update:page', e);
};

const updateItemsPerPage = (e: number) => {
  emits('update:itemsPerPage', e);
};

const fetchItems = () => {
  emits('fetchItems');
};

const headers = [
  { text: 'ID', value: 'id', sortable: false },
  { text: 'PDF名', value: 'name', sortable: false },
  { text: '担当者名', value: 'assistant_name', sortable: false },
  { text: 'PDFアップロード日', value: 'created_at', sortable: false },
  { text: 'ステータス', value: 'status_id', sortable: false },
  { text: '作業開始日', value: 'started_at', sortable: false },
  { text: '作業締切（残日数）', value: 'remaining_date', sortable: false },
  { text: '', value: 'resuming_work', sortable: false },
  /* { text: '', value: 'skip', sortable: false }, */
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': '行/ページ:',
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

const pageSelectItems = computed((): Array<FormItem> => {
  return [...Array(Math.ceil(props.total / props.itemsPerPage)).keys()].map(
    (i) => {
      return {
        value: i + 1,
        text: `${i + 1} / ${Math.ceil(props.total / props.itemsPerPage)}`,
      };
    }
  );
});
</script>
