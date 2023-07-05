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
      <template v-slot:item.name="{ item }">
        <div
          class="primary--text text-decoration-underline"
          style="cursor: pointer"
          @click="emits('downloadSds', item.uuid, item.company_id, item.name)"
        >
          <v-icon class="mr-3" v-if="!item.deleted_at">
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
          {{ item.name }}
        </div>
      </template>
      <template v-slot:item.first_check="{ item }">
        <div>
          {{ showLogUsers(item.assistant_logs) }}
        </div>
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
          v-if="item.status_id === StatusId.FIRST_CHECK_DONE.value"
          outlined
          color="primary"
          class="mx-3"
          @click="
            emits(
              'startOfWork',
              item.id,
              item.uuid,
              item.name,
              remainingDate(item.created_at),
              item
            );
            emits('fetchSdsCrossCheckComments', item.uuid);
          "
          >ダブルチェックを開始する</v-btn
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
import { Sds } from '@/interfaces/model/admin/sds';
import { AssistantLog } from '@/interfaces/model/admin/assistant_log';

const props = defineProps({
  safetyDataSheets: {
    type: Array as PropType<Array<Sds>>,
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
  (
    e: 'startOfWork',
    id: number,
    uuid: string,
    name: string,
    remainingDate: string,
    data: Sds
  ): void;
  (e: 'downloadSds', sdsId: string, companyId: string, fileName: string): void;
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchItems'): void;
  (e: 'fetchSdsCrossCheckComments', uuid: string): void;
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
  { text: '一次入力者', value: 'first_check', sortable: false, width: '120px' },
  { text: 'PDFアップロード日', value: 'created_at', sortable: false },
  { text: 'ステータス', value: 'status_id', sortable: false },
  { text: '作業締切（残日数）', value: 'remaining_date', sortable: false },
  { text: '', value: 'start_of_work', sortable: false },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': '行/ページ:',
};

const chipTextColor = (statusId: number): string => {
  switch (statusId) {
    case StatusId.PROCESSED.value:
      return 'primary';
    case StatusId.FIRST_CHECK_PROCESSING.value:
      return 'black';
    case StatusId.ASSORT_DONE.value:
      return 'red';
    default:
      return 'black';
  }
};

const chipBackgroundColor = (statusId: number): string => {
  switch (statusId) {
    case StatusId.PROCESSED.value:
      return '#AED2C8';
    case StatusId.FIRST_CHECK_PROCESSING.value:
      return '#FFE588';
    case StatusId.ASSORT_DONE.value:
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

const showLogUsers = (logs: Array<AssistantLog>): string => {
  const users =
    logs?.map((log) => {
      return `${log.user.last_name}${log.user.first_name}`;
    }) ?? [];
  return users.join('/');
};
</script>
