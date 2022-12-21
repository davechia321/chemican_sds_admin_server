<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <CompanySdsTable
            class="mt-2"
            :pageLength="1"
            :page="1"
            :safetyDataSheets="companyFiles"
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
  dispatchAdminGetCompanySdsData,
  dispatchAdminGetCompanySdses,
} from '@/store/main/actions';
import CompanySdsTable, {
  CompanySds,
} from '@/views/components/views/dashboard/AdminCompanyFileTableCompleted.vue';
import { onMounted, ref } from 'vue';
export interface PdfItem {
  id: string | undefined;
  name: string | undefined;
  remainingDate: string | undefined;
}

const companyFiles = ref<CompanySds[]>([]);

const fetchCompanySdses = async (): Promise<void> => {
  companyFiles.value.splice(0);
  const statusIdList = [StatusId.PROCESSED.value];
  const res = await dispatchAdminGetCompanySdses(store, {
    statusIdList: statusIdList,
  });
  if (res) {
    companyFiles.value = res.data.sdses;
  }
};

const downloadSds = async (
  sdsId: string,
  companyId: string,
  fileName: string
): Promise<void> => {
  const res = await dispatchAdminGetCompanySdsData(store, {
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
  await fetchCompanySdses();
});
</script>
