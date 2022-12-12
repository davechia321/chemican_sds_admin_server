<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row align-center" v-if="pdfBlob">
        <v-spacer></v-spacer>
        <div
          class="d-flex flex-row align-center text-center pdf-display-selector"
        >
          <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
          <v-select
            class="custom-form-item overflow-visible"
            :items="pdfDisplayOptions"
            item-text="name"
            item-value="value"
            v-model="selectedPdfDisplayOption"
            hide-details
            dense
            outlined
          >
          </v-select>
        </div>
      </div>

      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <v-card
            class="mt-2"
            color="secondary"
            outlined
            width="100%"
            v-if="!files.length"
          >
            <v-card-text>
              <div class="text-body1 text-left my-2">
                <v-icon large color="black">mdi-information</v-icon>
                データ登録について
              </div>
              <div v-if="companyFile" class="ma-5">
                <div> ID：{{ companyFile.id }} </div>
                <div> PDF名：{{ companyFile.name }} </div>
                <div> 担当者名： </div>
                <div>
                  ステータス：{{
                    StatusId.fromStatusId(companyFile.status_id).adminText
                  }}
                </div>
                <div>
                  作業開始日：{{ formatToDate(companyFile.created_at) }}
                </div>
                <div>
                  作業締切：<span
                    :class="remainingDateWarning(companyFile.created_at)"
                    >{{ remainingDate(companyFile.created_at) }}</span
                  >
                </div>
              </div>
              <div class="text-body1 text-left my-5">
                このPDFのテンプレートはこちらからダウンロードしてください。
              </div>
            </v-card-text>
          </v-card>

          <div
            class="text-body1 text-left font-weight-bold mt-4"
            v-if="!files.length"
          >
            Excelをアップロード
          </div>
          <div class="text-body1 text-left my-2" v-if="!files.length">
            <v-icon color="black">mdi-alert</v-icon>
            CSVは1つ選択してアップロードできます。アップロード後、正しく入力がなされているかシステムによる判定が行われます。
          </div>
          <v-card
            class="my-4"
            outlined
            width="100%"
            style="border: dashed #057857; cursor: pointer"
            @dragover.prevent
            @drop.prevent="selectFile"
            @click.stop="clickForm"
            v-if="!files.length"
          >
            <input
              ref="input"
              type="file"
              style="display: none"
              multiple
              accept="application/pdf"
              @change="selectFile"
            />
            <v-card-text>
              <div class="text-body1 text-center my-2">
                <v-icon large color="primary">mdi-file-document-outline</v-icon>
                ここにドラッグ&ドロップ
              </div>

              <div class="text-body1 text-center my-2">または</div>

              <div class="text-body1 text-center my-2">
                <v-icon large color="primary"
                  >mdi-arrow-up-circle-outline</v-icon
                >
                ファイルを選択してアップロード
              </div>
            </v-card-text>
          </v-card>
          <div
            class="text-body1 text-left font-weight-bold mt-4"
            v-if="files.length"
          >
            登録するSDS
          </div>
          <div class="text-body1 text-left my-2" v-if="files.length">
            下記ファイルをアップロードしてよろしいですか？
          </div>
          <UploadFileTable
            v-if="files.length"
            :files="files"
            @showPdf="showPdf"
          />
          <div v-if="files.length">
            <div class="text-body1 text-left my-2">全{{ files.length }}件</div>
            <BaseButtonOutlined
              width="10%"
              class="mr-2"
              text="キャンセル"
              @click="reset"
              :isLoading="isUploading"
            />
            <BaseButtonSubmit
              width="10%"
              text="登録"
              @click="createFiles"
              :isLoading="isUploading"
            />
          </div>
        </div>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { StatusId } from '@/lib/enum';
import { formatToDate } from '@/lib/formatter';
import { pdfDisplayOptions } from '@/lib/formItem';
import router from '@/router';
import { store } from '@/store/index';
import {
  dispatchAdminGetCompanyFile,
  dispatchCreateCompanyFiles,
} from '@/store/main/actions';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import { CompanyFile } from '@/views/components/views/dashboard/AdminCompanyFileTableProcessing.vue';
import UploadFileTable, {
  UploadFile,
} from '@/views/components/views/dashboard/UploadFileTable.vue';
import { DateTime } from 'luxon';
import { onMounted, reactive, ref } from 'vue';

const companyFile = ref<CompanyFile>();

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref<string>('');
const files = ref<Array<File>>([]);
const input = ref<null | HTMLInputElement>(null);
const isUploading = ref<boolean>(false);
const pdfFile = reactive<UploadFile>({
  lastModified: 0,
  lastModifiedDate: {},
  size: 0,
  name: '',
  type: '',
  webkitRelativePath: '',
});

const showPdf = async (file): Promise<void> => {
  pdfFile.name = file.name;

  const reader = new FileReader();
  reader.readAsDataURL(file);
  reader.onload = function () {
    pdfBlob.value = reader.result as string;
  };

  selectedPdfDisplayOption.value = 'max';
};

const clickForm = (): void => {
  input.value?.click();
};

const selectFile = (e): void => {
  let targetFiles: Array<any> = [];
  if (!e?.dataTransfer?.files?.length && !e?.target?.files?.length) {
    return;
  }
  // ドラッグ&ドロップの処理
  if (e?.dataTransfer?.files?.length) {
    targetFiles = [...e?.dataTransfer?.files] as Array<any>;
  }

  // クリックしてアップロードする処理
  if (e?.target?.files?.length) {
    targetFiles = [...e?.target?.files] as Array<any>;
  }

  let res = targetFiles.filter((file: File) => {
    return file.size <= 5 * 1024 * 1024;
  });
  res = res.filter((file: File) => {
    return file.name.split('.').pop() == 'pdf';
  });

  files.value.splice(0);
  files.value.push(...res);
};

const reset = (): void => {
  files.value.splice(0);
  pdfBlob.value = '';
  selectedPdfDisplayOption.value = 'none';
};

const createFiles = async (): Promise<void> => {
  if (!files.value.length) {
    return;
  }

  isUploading.value = true;

  const res = await dispatchCreateCompanyFiles(store, {
    companyId: store.state.main.company.uuid,
    form: {
      files: files.value,
      note: '',
    },
  });
  if (res?.status == 200) {
    router.push({ name: 'sdsList' });
  }

  isUploading.value = false;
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

const remainingDate = (dateTime: string | undefined): string => {
  if (!dateTime) {
    return '';
  }

  return (
    DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日') +
    `（残 ${parseInt(DateTime.fromISO(dateTime).diffNow('days').days)}日）`
  );
};

const remainingDateWarning = (dateTime: string | undefined): string => {
  if (!dateTime) {
    return '';
  }
  const remaining = parseInt(DateTime.fromISO(dateTime).diffNow('days').days);
  return remaining <= 3 ? 'red--text' : '';
};

onMounted(async (): Promise<void> => {
  input.value;
  await fetchAdminCompanyFile();
});
</script>
