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
      <template v-slot:item.name="{ item, index }">
        <div v-if="!item.deleted_at" class="sds-list-pdf-name">
          <v-icon
            class="mr-3"
            @click.stop="emits('showSdsDetail', item, index)"
          >
            mdi-file-pdf-box
          </v-icon>
          <span @click.stop="emits('showSdsDetail', item, index)">
            {{ omitString(item.name, 30) }}
          </span>
        </div>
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
      <template v-slot:item.status_id="{ item }">
        <div>
          {{ StatusId.fromStatusId(item.status_id).text }}
        </div>
      </template>
      <template v-slot:item.first_check="{ item }">
        <div>
          {{ showLogUsers(item.assistant_logs) }}
        </div>
      </template>
      <template v-slot:item.second_check="{ item }">
        <div>
          {{ showLogUsers(item.assistant_log_cross_checks) }}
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
import { FormItem } from '@/interfaces/lib/model';
import { DateTime } from 'luxon';
import { PropType, computed } from 'vue';

import { Sds } from '@/interfaces/model/general/sds';
import { StatusId } from '@/lib/enum';
import { formatToDate, omitString } from '@/lib/formatter';
import { AssistantLog } from '@/interfaces/model/admin/assistant_log';
import { AssistantLogCrossCheck } from '@/interfaces/model/admin/assistant_log_cross_check';

export interface CompanySds extends Sds {
  check: boolean;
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
        check: false,
        published_at: '2022-10-03',
        revised_at: '2022-10-03',
        created_at: '2022-10-03T06:40:48.580289',
        updated_at: '2022-10-03T06:40:48.580289',
        deleted_at: null,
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
  { text: 'ID', value: 'id', sortable: false, width: '30px' },
  { text: 'PDF名', value: 'name', sortable: false, width: '200px' },
  { text: '製品名', value: 'uuid', sortable: false, width: '280px' },
  { text: 'ステータス', value: 'status_id', sortable: false, width: '120px' },
  { text: '一次入力者', value: 'first_check', sortable: false, width: '120px' },
  {
    text: '二次入力者',
    value: 'second_check',
    sortable: false,
    width: '120px',
  },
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

const showLogUsers = (
  logs: Array<AssistantLog> | Array<AssistantLogCrossCheck>
): string => {
  const users =
    logs?.map((log) => {
      return `${log.user.last_name}${log.user.first_name}`;
    }) ?? [];
  return users.join('/');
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
