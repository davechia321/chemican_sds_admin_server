<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <CompanyFileTable
            class="mt-2"
            :pageLength="1"
            :page="1"
            :safetyDataSheets="companyFiles"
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
  dispatchAdminGetCompanyFiles,
  dispatchAdminUpdateCompanyFile,
} from '@/store/main/actions';
import CompanyFileTable, {
  CompanyFile,
} from '@/views/components/views/dashboard/AdminCompanyFileTableProcessing.vue';
import { onMounted, ref } from 'vue';

export interface PdfItem {
  id: string | undefined;
  uuid: string | undefined;
  name: string | undefined;
  remainingDate: string | undefined;
  data: CompanyFile | undefined;
}

const companyFiles = ref<CompanyFile[]>([]);

const fetchCompanyFiles = async (): Promise<void> => {
  companyFiles.value.splice(0);
  const statusIdList = [StatusId.ASSISTANT_CHECKING.value];
  const res = await dispatchAdminGetCompanyFiles(store, {
    statusIdList: statusIdList,
  });
  if (res) {
    companyFiles.value = res.data.files;
  }
};

const PdfToWorkWith = ref<PdfItem>();

const updateCompanyFile = async (
  fileId: string,
  data: CompanyFile
): Promise<void> => {
  const res = await dispatchAdminUpdateCompanyFile(store, {
    fileId: fileId,
    form: {
      country: data.country,
      name: data.name,
      note: data.note,
      status_id: StatusId.PROCESSED.value,
      published_at: data.published_at,
    },
  });
  if (res) {
    await fetchCompanyFiles();
  }
};

onMounted(async (): Promise<void> => {
  await fetchCompanyFiles();
});
</script>
