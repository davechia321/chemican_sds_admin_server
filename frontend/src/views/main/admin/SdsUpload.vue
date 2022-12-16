<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        {{ files }}
        <AdminFileUpload
          :files.sync="files"
          :companyFile="companyFile"
          :isUploading="isUploading"
          @postExcel="updateAdminFileByExcel"
          @updateFiles="updateFiles"
        />
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';

import { StatusId } from '@/lib/enum';
import router from '@/router';
import { store } from '@/store/index';
import {
  dispatchAdminGetCompanyFile,
  dispatchAdminUpdateCompanyFile,
} from '@/store/main/actions';
import { CompanyFile } from '@/views/components/views/dashboard/AdminCompanyFileTableProcessing.vue';
import AdminFileUpload from '@/views/components/views/dashboard/AdminFileUpload.vue';

const companyFile = ref<CompanyFile>();
const files = ref<Array<File>>([]);
const isUploading = ref<boolean>(false);

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

const fetchAdminCompanyFile = async (): Promise<void> => {
  const fileUuid = props.fileUuid;
  const res = await dispatchAdminGetCompanyFile(store, {
    fileUuid: fileUuid,
  });
  if (res) {
    companyFile.value = res.data.file;
  }
};

const updateAdminFileByExcel = async (): Promise<void> => {
  if (!files.value.length) {
    return;
  }

  isUploading.value = true;

  const payload = {
    fileUuid: props.fileUuid,
    form: {
      file: files.value[0],
      status_id: StatusId.PROCESSED.value,
      assistant_log_id: companyFile.value.assistant_logs[0].id,
    },
  };
  const res = await dispatchAdminUpdateCompanyFile(store, payload);
  if (res?.status == 200) {
    router.push({ name: 'adminSdsCompleted' });
  }

  isUploading.value = false;
};

const updateFiles = (e: any): void => {
  console.log(e);

  files.value.splice(0);
  files.value.push(...e);
};

onMounted(async (): Promise<void> => {
  console.log(files);
  await fetchAdminCompanyFile();
});
</script>
