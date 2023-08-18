<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row fill-height">
          <div class="sds-list-table mr-2 col-12">
            <DynamicListTable
              class="mt-2"
              :itemsPerPage.sync="limit"
              :page.sync="page"
              :total="total"
              :dynamicLists.sync="dynamicLists"
              :isLoading="isLoadingSdses"
              @fetchItems="
                fetchCompanySdses(), fetchCompanySdsesCountWithCondition()
              "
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
import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { store } from '@/store/index';
import { dispatchGetDynamicLists } from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import DynamicListTable from '@/views/components/views/dashboard/DynamicListTable.vue';

const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const isLoadingSdses = ref<boolean>(false);
const isLoadingSds = ref<boolean>(false);
const isEditing = ref<boolean>(false);

const dynamicLists = ref<Array<DynamicList>>([]);

const fetchDynamicLists = async () => {
  dynamicLists.value.splice(0);

  const res = await dispatchGetDynamicLists(store, {
    page: page.value - 1,
    limit: limit.value,
  });
  if (res && res.data) {
    total.value = res.data.total;
    dynamicLists.value = [...res.data.items];
  }
};
onMounted(async (): Promise<void> => {
  await fetchDynamicLists();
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
</style>
