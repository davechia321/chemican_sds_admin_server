<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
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
                <div>
                  PDF名：<span
                    class="primary--text text-decoration-underline"
                    style="cursor: pointer"
                    @click="
                      downloadPdfData(
                        companyFile.name,
                        companyFile.company_id,
                        companyFile.uuid
                      )
                    "
                    ><v-icon class="mr-3">mdi-file-document-outline</v-icon
                    >{{ companyFile.name }}</span
                  ></div
                >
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
              <div class="text-body1 text-left ma-5">
                このPDFのテンプレートは<a
                  href="https://docs.google.com/spreadsheets/u/1/d/1ZGWMkq685zAzyXmuaQBMyc9biXdoveI7g-NpDG-Iy4g/edit?usp=drive_web&ouid=101165837143205351274"
                  target="_blank"
                  >こちら</a
                >からダウンロードしてください。
              </div>
            </v-card-text>
          </v-card>
          <div v-if="!uploadAreaShow" class="mt-5">
            <v-btn
              @click="uploadAreaShow = true"
              color="red"
              class="mx-3 white--text"
              >修正CSVをアップロードする</v-btn
            >
            <div class="red--text ma-3"
              >※
              基本的には修正CSVの再アップロードしないようお願いします。GoodMoneyger担当者の指示があった場合のみ、再アップロードしてください。</div
            >
          </div>
          <div v-if="uploadAreaShow">
            <div
              class="text-body1 text-left font-weight-bold mt-4"
              v-if="!files.length"
            >
              Excelをアップロード
            </div>
            <div class="text-body1 text-left my-2" v-if="!files.length">
              <v-icon color="black">mdi-alert</v-icon>
              Excelは1つ選択してアップロードできます。アップロード後、正しく入力がなされているかシステムによる判定が行われます。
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
                accept="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
                @change="selectFile"
              />
              <v-card-text>
                <div class="text-body1 text-center my-2">
                  <v-icon large color="primary"
                    >mdi-file-document-outline</v-icon
                  >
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
            <UploadFileTable v-if="files.length" :files="files" />
            <div v-if="files.length" class="mt-5">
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
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { StatusId } from '@/lib/enum';
import { downloadPdfData } from '@/lib/fileDownload';
import {
  formatToDate,
  remainingDate,
  remainingDateWarning,
} from '@/lib/formatter';
import router from '@/router';
import { store } from '@/store/index';
import { dispatchAdminGetCompanyFile } from '@/store/main/actions';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import { CompanyFile } from '@/views/components/views/dashboard/AdminCompanyFileTableProcessing.vue';
import UploadFileTable from '@/views/components/views/dashboard/UploadFileTable.vue';
import { onMounted, ref } from 'vue';
import { dispatchAdminUpdateCompanyFile } from '../../../store/main/actions';

const companyFile = ref<CompanyFile>();

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

const uploadAreaShow = ref<boolean>(false);
const files = ref<Array<File>>([]);
const input = ref<null | HTMLInputElement>(null);
const isUploading = ref<boolean>(false);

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
    return file.name.split('.').pop() == 'xlsx';
  });

  files.value.splice(0);
  files.value.push(...res);
};

const reset = (): void => {
  files.value.splice(0);
};

const createFiles = async (): Promise<void> => {
  if (!files.value.length) {
    return;
  }

  isUploading.value = true;

  const form = new FormData();
  form.append('file', files.value[0]);
  form.append('status_id', String(StatusId.PROCESSED.value));

  const payload = {
    fileUuid: props.fileUuid,
    form: form,
  };
  const res = await dispatchAdminUpdateCompanyFile(store, payload);
  if (res?.status == 200) {
    router.push({ name: 'adminSdsCompleted' });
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

onMounted(async (): Promise<void> => {
  input.value;
  await fetchAdminCompanyFile();
});
</script>
