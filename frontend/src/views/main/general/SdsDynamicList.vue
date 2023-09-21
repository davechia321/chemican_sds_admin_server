<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-center">
          <div class="text-left my-1 text-subtitle-2">
            <v-icon color="info">mdi-information</v-icon>
            リストチェック完了：{{ lastCount }}件/{{
              uploadedTotal
            }}件、次回更新日時：{{ nextUpdateDate() }}
          </div>
          <v-spacer></v-spacer>
          <v-dialog v-model="dialog" width="500" :retain-focus="false">
            <template v-slot:activator="dialogActivator">
              <v-tooltip bottom>
                <template v-slot:activator="tooltipActivator">
                  <v-btn
                    class="ml-5 custom-form-item"
                    outlined
                    v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                    v-bind="{
                      ...tooltipActivator.attrs,
                      ...dialogActivator.attrs,
                    }"
                  >
                    <v-icon left>mdi-plus</v-icon>
                    リスト作成を依頼する
                  </v-btn>
                </template>
                <span>リスト作成を依頼します</span>
              </v-tooltip>
            </template>

            <v-card>
              <v-card-title class="text-h5 lighten-2">
                リスト作成依頼をする
              </v-card-title>
              <v-card-text>
                <p class="mb-0">企業名： {{ company.name }}</p>
                <p class="mb-0">
                  説明（作成したいリストの詳細を記載してください）
                </p>
                <v-textarea
                  v-model="description"
                  :rules="[required]"
                  :disabled="!hasSubscription"
                  name="description"
                  type="text"
                  outlined
                  dense
                  :class="{ 'custom-disabled': !hasSubscription }"
                />
                <p v-if="!hasSubscription" class="my-0 text-caption">
                  <span class="red--text"
                    >※ 有料プランでは、リスト作成依頼をすることができます。<br />
                    ※ 有料プランへのアップグレードは<a
                      href="https://goodmoneyger.zendesk.com/hc/ja/requests/new"
                      target="_blank"
                      >こちら</a
                    ></span
                  >
                </p>
              </v-card-text>

              <v-divider></v-divider>

              <v-card-actions>
                <v-spacer></v-spacer>
                <v-btn color="cancel" text @click="dialog = false">
                  キャンセル
                </v-btn>
                <v-btn
                  color="primary"
                  :disabled="!hasSubscription"
                  text
                  @click="requestDynamicList"
                >
                  送信する
                </v-btn>
              </v-card-actions>
            </v-card>
          </v-dialog>
        </div>
        <div class="d-flex flex-row fill-height">
          <div class="sds-list-table mr-2 col-12">
            <DynamicListTable
              class="mt-2"
              :itemsPerPage.sync="limit"
              :page.sync="page"
              :total="total"
              :dynamicLists.sync="dynamicLists"
              :isLoading="isLoadingSdses"
              @fetchItems="fetchDynamicLists()"
            />
          </div>
        </div>
      </div>
    </v-main>
  </div>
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
import { NavigationGuardNext, Route } from 'vue-router';

import { FormItem } from '@/interfaces/lib/model';
import { Sds } from '@/interfaces/model/general/sds';
import { StatusId, PlanId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { store } from '@/store/index';
import {
  dispatchGetDynamicLists,
  dispatchRequestDynamicList,
  dispatchGetCompanySdsesCount,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import DynamicListTable from '@/views/components/views/dashboard/DynamicListTable.vue';
import { required, requiredSelection, sqlSelect } from '@/lib/rule';

const nextUpdateDate = () => {
  const japanNow = new Date(
    new Date().toLocaleString('en-US', { timeZone: 'Asia/Tokyo' })
  );

  japanNow.setDate(japanNow.getDate() + 1);
  japanNow.setHours(0, 30, 0, 0);

  const nextUpdateTime = new Date(
    japanNow.toLocaleString('en-US', {
      timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone,
    })
  );

  const year = nextUpdateTime.getFullYear();
  const month = nextUpdateTime.getMonth() + 1;
  const date = nextUpdateTime.getDate();
  const hours = nextUpdateTime.getHours();
  const minutes = nextUpdateTime.getMinutes();

  return `${year}年${month}月${date}日${hours}時${minutes}分`;
};

const lastCount = ref<number>(0);
const total = ref<number>(0);
const uploadedTotal = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const isLoadingSdses = ref<boolean>(false);
const isLoadingSds = ref<boolean>(false);
const isEditing = ref<boolean>(false);

const dynamicLists = ref<Array<DynamicList>>([]);
const dialog = ref(false);
const description = ref('');
const company = ref({ ...readCompany(store) });
const uploadingToCompletedStatusIdList = ref<Array<number>>([
  ...StatusId.uploadingToCompletedValues(),
]);

const hasSubscription = computed((): boolean => {
  return readCompany(store)['plan_id'] > PlanId.FREE.value;
});

const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
    keywordList: [],
    statusIdList: uploadingToCompletedStatusIdList.value,
  });
  if (res) {
    uploadedTotal.value = res.data.total;
  }
};

const requestDynamicList = async () => {
  const payload = {
    companyName: company.value.name,
    description: description.value,
  };
  await dispatchRequestDynamicList(store, payload);
  dialog.value = false;
};

const fetchDynamicLists = async () => {
  dynamicLists.value.splice(0);

  const res = await dispatchGetDynamicLists(store, {
    page: page.value - 1,
    limit: limit.value,
  });
  if (res && res.data) {
    total.value = res.data.total;
    dynamicLists.value = [...res.data.items];
    lastCount.value = dynamicLists.value[0].last_count;
  }
};
onMounted(async (): Promise<void> => {
  await fetchDynamicLists();
  await fetchCompanySdsesCountWithAll();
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
.custom-disabled ::v-deep .v-input__slot {
  opacity: 0.5;
  background-color: #e0e0e0;
}
</style>
