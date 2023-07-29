<template>
  <v-main>
    <SampleAppBar
      :isExporting="isExporting"
      :exportDialog="exportDialog"
      @logout="logout"
      @exportToExcel="exportToExcel"
      @update:isExporting="updateIsExporting"
      @update:exportDialog="updateExportDialog"
    />
    <div class="main-container">
      <StatusBar></StatusBar>
      <div>
        <template>
          <div>
            <v-main class="d-flex flex-row fill-height pt-0">
              <div
                class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
              >
                <div class="d-flex flex-row align-start">
                  <router-link to="sample"
                    ><div class="font-bold primary--text">
                      < 一覧に戻る
                    </div></router-link
                  >
                  <v-spacer></v-spacer>
                </div>
                <div class="align-start mt-5">
                  <h2 class="font-bold" style="font-size: 20px">
                    {{ dynamicSdsList.name }}
                  </h2>
                  <div class="d-flex flex-row align-start mt-2">
                    <div class="mr-2">
                      最終更新日：{{ dynamicSdsList.updated_at }}
                    </div>
                    <div class="ml-2">
                      作成者：{{ dynamicSdsList.created_by }}
                    </div>
                  </div>
                </div>
                <div
                  class="mt-8"
                  style="
                    background-color: white;
                    border-radius: 3px;
                    color: #6c6c6c;
                    padding: 15px;
                  "
                >
                  {{ dynamicSdsList.overview }}
                </div>
                <div class="d-flex flex-row mt-8">
                  <div class="mr-2 text-center">
                    対象SDS
                    <div
                      class="font-bold"
                      style="color: #0f8277; font-size: 30px"
                    >
                      {{ dynamicSdsList.sds }}
                    </div>
                  </div>
                  <div class="ml-2 text-center">
                    確認済み
                    <div class="font-bold" style="font-size: 30px">
                      {{ dynamicSdsList.confirmed }}
                    </div>
                  </div>
                  <v-spacer></v-spacer>
                  <div class="d-flex flex-row align-end fill-height">
                    <v-btn
                      @click="dialog = true"
                      class="ml-5 custom-form-item"
                      outlined
                    >
                      一括エクスポート
                    </v-btn>
                  </div>
                </div>
                <v-data-table
                  :headers="headers"
                  :items="dynamicSdsList.list"
                  class="elevation-1 transparent-table mt-5"
                  :show-select="true"
                >
                  <template v-slot:item.product_names="{ item }">
                    <v-chip
                      label
                      class="date-orber-chip mx-1"
                      x-small
                      v-for="pn in item.product_names"
                    >
                      {{ omitString(pn, 10) }}
                    </v-chip>
                  </template>
                  <template v-slot:item.confirmed="{ item }">
                    <div>
                      <div
                        class="d-flex flex-row align-items-center"
                        v-if="item.confirmed === '確認済み'"
                      >
                        <v-icon color="green">mdi-check-circle</v-icon>
                        <span style="line-height: 1rem">
                          <span style="color: #0f8277">{{
                            item.confirmed
                          }}</span
                          ><br />
                          <span style="font-size: 0.65rem">ケミカン太郎</span>
                        </span>
                      </div>
                      <div
                        class="d-flex flex-row align-items-center"
                        v-else-if="item.confirmed === '確認中'"
                      >
                        <v-icon color="red">mdi-record-circle</v-icon>
                        <span style="line-height: 1rem">
                          <span style="color: red">{{ item.confirmed }}</span
                          ><br />
                          <span style="font-size: 0.65rem">ケミカン太郎</span>
                        </span>
                      </div>
                      <div class="d-flex flex-row align-items-center" v-else>
                        <v-icon color="grey">mdi-record-circle</v-icon>
                        <span style="line-height: 1rem">
                          <span>{{ item.confirmed }}</span
                          ><br />
                          <span style="font-size: 0.65rem">ケミカン太郎</span>
                        </span>
                      </div>
                    </div>
                  </template>
                </v-data-table>
              </div>
            </v-main>
          </div>
        </template>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import {
  computed,
  defineComponent,
  onMounted,
  reactive,
  ref,
  watch,
} from 'vue';
import SampleAppBar from '@/views/components/views/dashboard/SampleAppBar.vue';
import StatusBar from '@/views/components/views/dashboard/StatusBar.vue';
import { formatToDate, omitString } from '@/lib/formatter';

defineProps({
  isExporting: {
    type: Boolean,
    default: false,
  },
  exportDialog: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'exportToExcel'): void;
  (e: 'update:isExporting', isExporting: boolean): void;
  (e: 'update:exportDialog', exportDialog: boolean): void;
  (e: 'logout'): void;
}>();

const logout = (): void => {
  emits('logout');
};

const exportToExcel = (): void => {
  emits('exportToExcel');
};

const updateIsExporting = (e: boolean): void => {
  emits('update:isExporting', e);
};

const updateExportDialog = (e: boolean): void => {
  emits('update:exportDialog', e);
};

const dialog = ref(false);
const headers = [
  {
    text: 'PDF名',
    value: 'name',
  },
  { text: '製品名', value: 'product_names' },
  { text: '確認済み', value: 'confirmed' },
  { text: 'データ化', value: 'status' },
  { text: 'SDS改訂日', value: 'updated_at' },
  { text: 'PDFアップロード日', value: 'created_at' },
];
const items = ref([
  {
    id: 3,
    name: '安衛法改訂（2023年4月）で追加された対象物質を含む可能性のあるSDS',
    sds: 3,
    confirmed: 1,
    overview: '対象物質が含まれる、または非公開物質が含まれるSDSを対象とした',
    updated_at: '2023年07年07日',
    created_by: 'ケミカン運営',
    new: true,
    list: [
      {
        name: 'AAA-001',
        product_names: ['AAA-001(white)', 'AAA-001(black)'],
        confirmed: '確認済み',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
      {
        name: 'AAA-002',
        product_names: ['AAA-002'],
        confirmed: '確認中',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
      {
        name: 'AAA-003',
        product_names: ['AAA-003(red)', 'AAA-003(white)'],
        confirmed: '確認前',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
    ],
  },
  {
    id: 2,
    name: 'SVHC改訂（2023年4月）で追加された対象物質を含む可能性のあるSDS',
    sds: 4,
    confirmed: 1,
    overview: '対象物質が含まれる、または非公開物質が含まれるSDSを対象とした',
    updated_at: '2023年07年01日',
    created_by: 'ケミカン運営',
    new: true,
    list: [
      {
        name: 'BBB-001',
        product_names: ['BBB-001(white)', 'BBB-001(black)'],
        confirmed: '確認済み',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
      {
        name: 'BBB-002',
        product_names: ['BBB-002'],
        confirmed: '確認中',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
      {
        name: 'BBB-003',
        product_names: ['BBB-003(red)', 'BBB-003(white)'],
        confirmed: '確認前',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
      {
        name: 'BBB-004',
        product_names: ['BBB-004'],
        confirmed: '確認前',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
    ],
  },
  {
    id: 1,
    name: 'SDS更新日から5年以上経っている可能性のあるSDS',
    sds: 2,
    confirmed: 2,
    overview: 'SDS更新日から5年以上経っている可能性のあるSDSを対象とした',
    updated_at: '2023年05年010日',
    created_by: 'ケミカン運営',
    new: false,
    list: [
      {
        name: 'CCC-001',
        product_names: ['CCC-001(white)', 'CCC-001(black)'],
        confirmed: '確認済み',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
      {
        name: 'CCC-002',
        product_names: ['CCC-002'],
        confirmed: '確認済み',
        status: '分析完了',
        updated_at: '2020年07月07日',
        created_at: '2021年07月07日',
      },
    ],
  },
]);

const dynamicSdsList = ref([]);

onMounted(() => {
  const params = new URLSearchParams(location.href.split('?')[1]);
  console.log(params.get('item'));
  const item_id = params.get('item');
  console.log(item_id);
  dynamicSdsList.value = items.value.find((item) => item.id == item_id);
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
</style>
