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
                  <v-spacer></v-spacer>
                  <div class="d-flex flex-row align-end fill-height">
                    <v-btn
                      @click="dialog = true"
                      class="ml-5 custom-form-item"
                      outlined
                    >
                      リスト作成依頼
                    </v-btn>
                  </div>
                </div>

                <div class="d-flex flex-row align-start">
                  <v-data-table
                    :headers="headers"
                    :items="items"
                    class="elevation-1 transparent-table"
                  >
                    <template v-slot:item="{ item }">
                      <tr @click="navigate(item.id)">
                        <td>
                          <div class="font-bold d-flex flex-row align-start">
                            <div :class="item.new ? 'new-label' : 'fake-label'">
                              NEW
                            </div>
                            <router-link
                              style="text-decoration: none !important"
                              :to="`/sample2?item=${item.id}`"
                              ><div style="color: black">
                                {{ item.name }}
                              </div></router-link
                            >
                          </div>
                        </td>
                        <td>{{ item.sds }}</td>
                        <td>{{ item.overview }}</td>
                        <td>{{ item.updated_at }}</td>
                        <td>{{ item.created_by }}</td>
                      </tr>
                    </template>
                  </v-data-table>
                </div>
              </div>
            </v-main>
            <v-dialog v-model="dialog" max-width="600">
              <v-card>
                <v-card-title class="headline"
                  >リスト作成条件を送付ください</v-card-title
                >

                <v-card-text>
                  <v-textarea
                    outlined
                    name="input-7-4"
                    label="リスト作成条件"
                  ></v-textarea>
                </v-card-text>

                <v-card-actions>
                  <v-spacer></v-spacer>

                  <v-btn color="green darken-1" text @click="dialog = false">
                    キャンセル
                  </v-btn>

                  <v-btn color="green darken-1" text @click="dialog = false">
                    送信する
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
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
import router from '@/router';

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
    text: 'リスト名',
    sortable: false,
    value: 'name',
  },
  { text: '対象SDS', value: 'sds' },
  { text: '概要', value: 'overview' },
  { text: '最終更新日', value: 'updated_at' },
  { text: '作成者', value: 'created_by' },
];
const items = [
  {
    id: 3,
    name: '安衛法改訂（2023年4月）で追加された対象物質を含む可能性のあるSDS',
    sds: 3,
    confirmed: 1,
    overview: '対象物質が含まれる、または非公開物質が含まれるSDSを対象とした',
    updated_at: '2023年07年07日',
    created_by: 'ケミカン運営',
    new: true,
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
  },
  {
    id: 1,
    name: 'SDS更新日から5年以上経っている可能性のあるSDS',
    sds: 2,
    confirmed: 2,
    overview: 'SDS更新日から5年以上経っている可能性のあるSDSを対象とした',
    updated_at: '2023年05年10日',
    created_by: 'ケミカン運営',
    new: false,
  },
];

const navigate = (id) => {
  router.push(`/sample2?item=${id}`);
};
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
</style>
