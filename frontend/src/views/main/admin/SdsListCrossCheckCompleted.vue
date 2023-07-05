<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <AdminCompanySdsTableCompletedCrossCheck
            class="mt-2"
            :itemsPerPage.sync="limit"
            :page.sync="page"
            :total="total"
            :safetyDataSheets="assistantLogCrossChecks"
            :isLoading="isLoadingSdses"
            @fetchItems="fetchSdses"
            @downloadSds="downloadSds"
          />
        </div>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { StatusId } from '@/lib/enum';
import { store } from '@/store/index';
import {
  dispatchAdminGetAssistantLogCrossChecksWithSds,
  dispatchAdminGetSdsPdf,
} from '@/store/main/actionsAdmin';
import AdminCompanySdsTableCompletedCrossCheck from '@/views/components/views/dashboard/AdminCompanySdsTableCompletedCrossCheck .vue';
import { onMounted, ref } from 'vue';
import { AssistantLogCrossCheck } from '@/interfaces/model/admin/assistant_log_cross_check';

const assistantLogCrossChecks = ref<Array<AssistantLogCrossCheck>>([]);
const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const isLoadingSdses = ref<boolean>(false);

const fetchSdses = async (): Promise<void> => {
  isLoadingSdses.value = true;

  assistantLogCrossChecks.value.splice(0);
  const statusIdList = [
    // アドホックな一時的な変更
    StatusId.FIRST_CHECK_PROCESSING.value,
    StatusId.FIRST_CHECK_DONE.value,
    // ここまで
    StatusId.SECOND_CHECK_DONE.value,
    StatusId.PROCESSED.value,
    StatusId.COMPLETED.value,
  ];
  const res = await dispatchAdminGetAssistantLogCrossChecksWithSds(store, {
    userId: store.state.main.userProfile.uuid,
    page: page.value - 1,
    limit: limit.value,
    showDeletedSds: true,
    statusIdList: statusIdList,
  });
  if (res) {
    total.value = res.data.total;
    assistantLogCrossChecks.value = [
      ...res.data.assistant_log_cross_checks.map((x) => {
        return {
          id: x.id,
          user_id: x.user_id,
          sds_id: x.sds_id,
          started_at: x.started_at,
          ended_at: x.ended_at,
          created_at: x.created_at,
          updated_at: x.updated_at,
          deleted_at: x.deleted_at,
          user: x.user,
          sds: x.sds,
        };
      }),
    ];
  }

  isLoadingSdses.value = false;
};

const downloadSds = async (
  sdsId: string,
  companyId: string,
  fileName: string
): Promise<void> => {
  const res = await dispatchAdminGetSdsPdf(store, {
    companyId: companyId,
    fileUuid: sdsId,
  });
  if (res) {
    let element = document.createElement('a');
    // @ts-ignore
    element.href = `data:application/pdf;base64,${res.data.data}`;
    element.download = fileName;
    element.target = '_blank';
    element.click();
  }
};

onMounted(async (): Promise<void> => {
  await fetchSdses();
});
</script>
