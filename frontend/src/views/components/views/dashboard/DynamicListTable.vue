<template>
  <div>
    <v-data-table
      class="shades transparent"
      :headers="headers"
      :items="dynamicLists"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      :loading="isLoading"
      @update:page="updatePage($event), fetchItems()"
      @update:items-per-page="updateItemsPerPage($event), fetchItems()"
      :footer-props="footerProps"
    >
      <template v-slot:item="{ item }">
        <tr
          @click="item.total !== 0 ? navigate(item.id) : null"
          :class="{ 'pointer-cursor': item.total !== 0 }"
        >
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            <div class="font-bold d-flex flex-row align-start">
              <div
                :class="
                  newJudge(item.created_at, item.updated_at, item.total)
                    ? 'new-label'
                    : 'fake-label'
                "
              >
                NEW
              </div>
              <div style="color: black">
                {{ item.name }}
              </div>
            </div>
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
              textAlign: 'center',
            }"
          >
            {{ item.total }}
          </td>
          <td
            class="description-text"
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            {{ item.description }}
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            {{ formatToDate(item.updated_at) }}
          </td>
          <td
            :style="{
              paddingTop: '20px !important',
              paddingBottom: '20px !important',
            }"
          >
            ケミカン運営
          </td>
        </tr>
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
import router from '@/router';

export interface DynamicList {
  name: string;
  description: string;
  created_by: string;
  total: number;
  updated_at: string;
  id: number;
}

const props = defineProps({
  dynamicLists: {
    type: Array as PropType<Array<DynamicList>>,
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
  {
    text: 'リスト名',
    sortable: false,
    value: 'name',
    width: '200px',
  },
  { text: '対象SDS', value: 'total', width: '65px' },
  { text: '概要', value: 'description', width: '400px' },
  { text: '最終更新日', value: 'updated_at', width: '100px' },
  { text: '作成者', value: 'created_by', width: '90px' },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
  'items-per-page-text': '行/ページ:',
};

const newJudge = (
  createdAt: string | undefined,
  updatedAt: string | undefined,
  total: number
): boolean => {
  if (total === 0) {
    return false;
  }

  if (!updatedAt) {
    return false;
  }

  return new Date().getTime() - DateTime.fromISO(updatedAt) <= 1209600000
    ? true
    : false;
};

const navigate = (id) => {
  router.push({
    name: 'sdsDynamicListResult',
    params: { id: id },
  });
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
<style lang="scss" scoped>
.transparent-table {
  background: transparent !important;
  box-shadow: none !important;
  width: 100%;
}

.v-data-table__wrapper {
  overflow-x: auto;
}
.transparent-table td,
.transparent-table th {
  padding: 10px !important; // 上下のpaddingを調整
}
.font-bold {
  font-weight: 900;
}
.new-label {
  color: #fff;
  background-color: #0f8277;
  padding: 1px 5px;
  font-size: 0.7rem;
  margin-right: 5px;
  border-radius: 5px;
}
::v-deep .v-data-table__wrapper tbody tr td {
  padding: 10px !important;
}
.fake-label {
  color: transparent;
  background-color: transparent;
  padding: 1px 5px;
  border-radius: 5px;
}
::v-deep .description-text {
  white-space: pre-line !important;
}
::v-deep .v-data-table__wrapper tbody tr td {
  vertical-align: top; // 上詰めに設定
  margin: 20px !important;
}
::v-deep .v-data-table__wrapper tbody .pointer-cursor {
  cursor: pointer;
}
</style>
