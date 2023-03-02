<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <AdminFileUpload
          :files.sync="files"
          :companyFile="companyFile"
          :isUploading="isUploading"
          @postExcel="updateAdminFileByExcel"
          @updateFiles="updateFiles"
          @downloadSds="downloadSds"
        />
      </div>
      <v-alert
        class="mt-2"
        v-model="hasError"
        type="error"
        border="left"
        dismissible
        colored-border
      >
        <p class="my-0">[message]</p>
        <div>
          {{ error.message }}
        </div>
        <p class="my-0">[filename_and_date]</p>
        <div v-for="(value, key) in error.filename_and_date">
          行番号: {{ key }}<br />
          <p v-for="(value, key) in value" class="my-0">
            {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
          </p>
        </div>
        <br />
        <p class="my-0">[section_1]</p>
        <div v-for="(value, key) in error.section_1">
          行番号: {{ key }}<br />
          <p v-for="(value, key) in value" class="my-0">
            {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
          </p>
        </div>
        <br />
        <p class="my-0">[section_2]</p>
        <div v-for="(value, key) in error.section_2">
          行番号: {{ key }}<br />
          <p v-for="(value, key) in value" class="my-0">
            {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
          </p>
        </div>
        <br />
        <p class="my-0">[section_3]</p>
        <div v-for="(value, key) in error.section_3">
          行番号: {{ key }}<br />
          <p v-for="(value, key) in value" class="my-0">
            {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
          </p>
        </div>
        <br />
        <p class="my-0">[section_8]</p>
        <div v-for="(value, key) in error.section_8">
          行番号: {{ key }}<br />
          <p v-for="(value, key) in value" class="my-0">
            {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
          </p>
        </div>
        <br />
        <p class="my-0">[section_9]</p>
        <div v-for="(value, key) in error.section_9">
          行番号: {{ key }}<br />
          <p v-for="(value, key) in value" class="my-0">
            {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
          </p>
        </div>
        <br />
        <p class="my-0">[section_14]</p>
        <div v-for="(value, key) in error.section_14">
          行番号: {{ key }}<br />
          <p v-for="(value, key) in value" class="my-0">
            {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
          </p>
        </div>
      </v-alert>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue';

import { StatusId } from '@/lib/enum';
import router from '@/router';
import { store } from '@/store/index';
import {
  dispatchAdminGetCompanySds,
  dispatchAdminGetCompanySdsData,
  dispatchAdminUpdateCompanySds,
} from '@/store/main/actions';
import AdminFileUpload from '@/views/components/views/dashboard/AdminFileUpload.vue';
import { CompanySds } from '@/views/components/views/dashboard/CompanySdsTable.vue';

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
const files = ref<Array<File>>([]);
const isUploading = ref<boolean>(false);
const hasError = ref<boolean>(false);
const error = reactive<Object>({
  message: {},
  filename_and_date: {},
  section_1: {},
  section_2: {},
  section_3: {},
  section_9: {},
  section_14: {},
});

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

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
    companyFile.value.assistant_logs = res.data.sds.assistant_logs;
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
      status_id: StatusId.ASSISTANT_DONE.value,
      assistant_log_id: companyFile.value.assistant_logs[0].id,
    },
  };
  const res = await dispatchAdminUpdateCompanySds(store, payload);
  if (res?.status == 200) {
    router.push({ name: 'adminSdsCompleted' });
  }
  if (res.status == 400 && res.data) {
    hasError.value = true;
    error.message = res.data.message;
    error.filename_and_date = res.data.filename_and_date;
    error.section_1 = res.data.section_1;
    error.section_2 = res.data.section_2;
    error.section_3 = res.data.section_3;
    error.section_9 = res.data.section_9;
    error.section_8 = res.data.section_8;
    error.section_14 = res.data.section_14;
    updateFiles([]);
  }

  isUploading.value = false;
};

const updateFiles = (e: any): void => {
  files.value.splice(0);
  files.value.push(...e);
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
