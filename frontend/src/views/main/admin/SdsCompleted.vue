<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <AdminFileUpload
          :files.sync="files"
          :fileUuid="props.fileUuid"
          :companyFile="companyFile"
          :uploadAreaShow="uploadAreaShow"
          :isUploading="isUploading"
          @uploadAreaShowToggle="uploadAreaShowToggle"
          @postExcel="updateAdminFileByExcel"
          @downloadSds="downloadSds"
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
  dispatchAdminGetCompanySds,
  dispatchAdminGetCompanySdsData,
  dispatchAdminUpdateCompanySds,
} from '@/store/main/actions';
import { CompanySds } from '@/views/components/views/dashboard/AdminCompanyFileTableProcessing.vue';
import AdminFileUpload from '@/views/components/views/dashboard/AdminFileUpload.vue';

const companyFile = ref<CompanySds>({
  id: 0,
  uuid: '',
  country: null,
  name: '',
  note: '',
  company_id: '',
  status_id: 0,
  user_id: '',
  timestamp: 0,
  published_at: '',
  created_at: '',
  updated_at: '',
  deleted_at: '',
  assistant_logs: [],
});
const uploadAreaShow = ref<boolean>(false);
const files = ref<Array<File>>([]);
const isUploading = ref<boolean>(false);

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

const uploadAreaShowToggle = (): void => {
  uploadAreaShow.value = !uploadAreaShow.value;
};

const fetchAdminCompanySds = async (): Promise<void> => {
  const fileUuid = props.fileUuid;
  const res = await dispatchAdminGetCompanySds(store, {
    fileUuid: fileUuid,
  });
  if (res) {
    companyFile.value.uuid = res.data.sds.uuid;
    companyFile.value.id = res.data.sds.id;
    companyFile.value.country = res.data.sds.country;
    companyFile.value.name = res.data.sds.name;
    companyFile.value.note = res.data.sds.note;
    companyFile.value.company_id = res.data.sds.company_id;
    companyFile.value.status_id = res.data.sds.status_id;
    companyFile.value.user_id = res.data.sds.user_id;
    companyFile.value.timestamp = res.data.sds.timestamp;
    companyFile.value.published_at = res.data.sds.published_at;
    companyFile.value.assistant_logs = res.data.sds.assistant_logs
      ? res.data.sds.assistant_logs
      : [];
    companyFile.value.created_at = res.data.sds.created_at;
    companyFile.value.updated_at = res.data.sds.updated_at;
    companyFile.value.deleted_at = res.data.sds.deleted_at;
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
  const res = await dispatchAdminUpdateCompanySds(store, payload);
  if (res?.status == 200) {
    router.push({ name: 'adminSdsCompleted' });
  }

  isUploading.value = false;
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
  await fetchAdminCompanySds();
});
</script>
