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
      :pdfName="pdfName"
    >
      <template v-slot:item.name="{ item }">
        <div @click="emits('showPdf', item)" class="sds-list-pdf-name">
          <v-icon :class="pdfNameTextColor(item.name)">mdi-file-pdf-box</v-icon>
          <span :class="pdfNameTextColor(item.name)">
            {{ omitString(item.name, 20) }}
          </span>
        </div>
      </template>
      <template v-slot:item.assistant_name="{ item }">
        <v-chip small text-color="red" color="#F2D9D9">未定</v-chip>
      </template>
      <template v-slot:item.created_at="{ item }">
        {{ formatToDate(item.created_at) }}
      </template>
      <template v-slot:item.language_id="{ item }">
        <v-chip
          small
          :text-color="languageChipTextColor(item.language_id)"
          :color="languageChipBackgroundColor(item.language_id)"
          >{{ LanguageId.fromLanguageId(item.language_id).text }}</v-chip
        >
      </template>
      <template v-slot:item.is_embedded="{ item }">
        <v-chip
          small
          :text-color="isEmbeddedChipTextColor(item.is_embedded)"
          :color="isEmbeddedChipBackgroundColor(item.is_embedded)"
          >{{ item.is_embedded ? '可' : '不可' }}</v-chip
        >
      </template>
      <template v-slot:item.fee="{ item }"> {{ item.fee }}円 </template>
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
      <template v-slot:item.assort="{ item }">
        <v-btn
          v-if="isManagerAndMore"
          outlined
          color="primary"
          class="mx-3"
          @click="
            emits(
              'assort',
              item.id,
              item.uuid,
              item.name,
              remainingDate(item.created_at),
              item
            );
            emits('fetchSdsAssortLogs', item.uuid);
          "
          >再仕分けを開始する</v-btn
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
import { FormItem } from '@/interfaces/lib/model';
import { computed, onMounted, PropType, ref } from 'vue';

import { LanguageId, RoleId, StatusId } from '@/lib/enum';
import {
formatToDate,
omitString,
remainingDate,
remainingDateWarning,
} from '@/lib/formatter';
import { store } from '@/store/index';
import { readUserProfile } from '@/store/main/getters';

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
  revised_at: string;
  assistant_logs: Array<{
    id: number;
    sds_id: string;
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
  is_embedded: boolean;
  fee: number;
  language_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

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
  pdfName: {
    type: String,
    default: '',
  },
});

const emits = defineEmits<{
  (
    e: 'assort',
    id: number,
    uuid: string,
    name: string,
    remainingDate: string,
    data: Sds
  ): void;
  (e: 'fetchSdsAssortLogs', uuid: string): void;
  (e: 'showPdf', item: Sds);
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

const headers = ref([
  { text: 'ID', value: 'id', sortable: false },
  { text: 'PDF名', value: 'name', sortable: false },
  { text: '担当者名', value: 'assistant_name', sortable: false },
  { text: 'PDFアップロード日', value: 'created_at', sortable: false },
  { text: '言語', value: 'language_id', sortable: false },
  { text: 'コピペ', value: 'is_embedded', sortable: false },
  { text: '単価', value: 'fee', sortable: false },
  { text: 'ステータス', value: 'status_id', sortable: false },
  { text: '作業締切（残日数）', value: 'remaining_date', sortable: false },
  { text: '', value: 'assort', sortable: false },
]);

const isAdmin = (): boolean => {
  const roleId = readUserProfile(store)['role_id'];
  return roleId == RoleId.ADMIN.value;
};

const footerProps = {
  'items-per-page-options': [15],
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

const isEmbeddedChipTextColor = (isEmbedded: boolean): string => {
  return isEmbedded ? 'primary' : 'red';
};

const isEmbeddedChipBackgroundColor = (isEmbedded: boolean): string => {
  return isEmbedded ? '#AED2C8' : '#F2D9D9';
};

const languageChipTextColor = (languageId: number): string => {
  switch (languageId) {
    case LanguageId.JAPANESE.value:
      return 'primary';
    case LanguageId.ENGLISH.value:
      return 'red';
    default:
      return 'red';
  }
};

const languageChipBackgroundColor = (languageId: number): string => {
  switch (languageId) {
    case LanguageId.JAPANESE.value:
      return '#AED2C8';
    case LanguageId.ENGLISH.value:
      return '#F2D9D9';
    default:
      return '#F2D9D9';
  }
};

const isManagerAndMore = computed((): boolean => {
  const roleId = readUserProfile(store)['role_id'];

  return roleId >= RoleId.MANAGER.value;
});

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

const pdfNameTextColor = (name: String): string => {
  return name == props.pdfName ? 'primary--text' : 'none';
};

onMounted(() => {
  if (!isManagerAndMore.value) headers.value.pop();
});
</script>
