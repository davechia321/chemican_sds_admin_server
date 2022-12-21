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
} from '@/views/components/views/dashboard/AdminCompanyFileTableProcessing.vue';
import { onMounted, ref } from 'vue';

export interface PdfItem {
  id: number;
  uuid: string;
  name: string;
  remainingDate: string;
  data: CompanySds;
}

const companyFiles = ref<CompanySds[]>([]);

const dialogShow = ref<boolean>(false);

const fetchCompanySdses = async (): Promise<void> => {
  companyFiles.value.splice(0);
  const statusIdList = [StatusId.ASSISTANT_CHECKING.value];
  const res = await dispatchAdminGetCompanySdses(store, {
    statusIdList: statusIdList,
  });
  if (res) {
    companyFiles.value = res.data.sdses;
  }
};

const PdfToWorkWith = ref<PdfItem>();

const updateCompanySds = async (
  fileId: string,
  data: CompanySds
): Promise<void> => {
  await fetchCompanySdses();
};

const startOfWork = (
  id: number,
  uuid: string,
  name: string,
  remainingDate: string,
  data: CompanySds
): void => {
  dialogShow.value = true;
  PdfToWorkWith.value = {
    id: id,
    uuid: uuid,
    name: name,
    remainingDate: remainingDate,
    data: data,
  };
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
