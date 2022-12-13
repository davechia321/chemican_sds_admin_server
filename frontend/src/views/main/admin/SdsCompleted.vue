<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <AdminFileUpload
          :fileUuid="props.fileUuid"
          :companyFile="companyFile"
          :uploadAreaShow="uploadAreaShow"
          @uploadAreaShowToggle="uploadAreaShowToggle"
        />
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { store } from '@/store/index';
import { dispatchAdminGetCompanyFile } from '@/store/main/actions';
import { CompanyFile } from '@/views/components/views/dashboard/AdminCompanyFileTableProcessing.vue';
import AdminFileUpload from '@/views/components/views/dashboard/AdminFileUpload.vue';
import { onMounted, ref } from 'vue';

const companyFile = ref<CompanyFile>();
const uploadAreaShow = ref<boolean>(false);

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

const uploadAreaShowToggle = (): void => {
  uploadAreaShow.value = !uploadAreaShow.value;
};

const fetchAdminCompanyFile = async (): Promise<void> => {
  const fileUuid = props.fileUuid;
  const res = await dispatchAdminGetCompanyFile(store, {
    fileUuid: fileUuid,
  });
  if (res) {
    companyFile.value = res.data.file;
  }
};

onMounted(async (): Promise<void> => {
  await fetchAdminCompanyFile();
});
</script>
