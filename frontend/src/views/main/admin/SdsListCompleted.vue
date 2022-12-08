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
            pageType="completed"
            @startOfWork="startOfWork"
          />
        </div>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { AdminStatusId } from '@/lib/enum';
import { store } from '@/store/index';
import { dispatchAdminGetCompanyFiles } from '@/store/main/actions';
import CompanyFileTable, {
  CompanyFile,
} from '@/views/components/views/dashboard/AdminCompanyFileTable.vue';
import { onMounted, ref } from 'vue';
export interface PdfItem {
  id: string | undefined;
  name: string | undefined;
  remainingDate: string | undefined;
}

const companyFiles = ref<CompanyFile[]>([]);

const fetchCompanyFiles = async (): Promise<void> => {
  companyFiles.value.splice(0);
  const statusIdList = [AdminStatusId.PROCESSED.value];
  const res = await dispatchAdminGetCompanyFiles(store, {
    statusIdList: statusIdList,
  });
  if (res) {
    companyFiles.value.push(
      ...res.data.files.map((x) => {
        return { ...x };
      })
    );
  }
};

onMounted(async (): Promise<void> => {
  await fetchCompanyFiles();
});
</script>
