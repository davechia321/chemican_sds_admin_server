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
                SDS登録時の注意事項
              </div>
              <ul>
                <li>
                  ファイル形式はPDF(.pdf)です。Excel, Word, PNG, ZIP,
                  docx等のファイル形式は正常に登録できません。
                </li>
                <li>
                  アップロードできるファイル容量は、1ファイルあたり最大10MBです。超過するとアップロードできません。
                </li>
                <li>
                  PDFは複数枚まとめて(上限100枚まで)アップロードできます。
                </li>
              </ul>
              <div class="text-body1 text-left my-5">
                詳細は<router-link :to="{ name: 'help' }"
                  >ヘルプページ</router-link
                >をご確認ください。
              </div>
            </v-card-text>
          </v-card>

          <div
            class="text-body1 text-left font-weight-bold mt-4"
            v-if="!files.length"
          >
            PDFをアップロード
          </div>
          <div class="text-body1 text-left my-2" v-if="!files.length">
            <v-icon color="black">mdi-alert</v-icon>
            PDFは複数枚まとめてアップロードできます。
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

        <div
          v-bind:class="{
            'd-none': selectedPdfDisplayOption === 'none',
            'col-6': selectedPdfDisplayOption === 'default',
            'col-4': selectedPdfDisplayOption === 'min',
            'col-8': selectedPdfDisplayOption === 'max',
          }"
        >
          <PdfViewer
            v-if="selectedPdfDisplayOption != 'none'"
            :pdf="pdfBlob"
            :fileName="pdfFile.name"
            :pdpageScalefApp="pdpageScalefApp"
          >
          </PdfViewer>
        </div>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { computed, ref, reactive, onMounted } from 'vue';

import {
  dispatchCreateCompanySdses,
  dispatchGetCompanySdsesCount,
} from '@/store/main/actions';
import { commitAddNotification } from '@/store/main/mutations';
import { store } from '@/store/index';
import router from '@/router';
import { pdfDisplayOptions } from '@/lib/formItem';
import { MAX_FILE_SIZE } from '@/lib/constant';
import { Parallel } from '@/plugins/promise';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import UploadFileTable, {
  UploadFile,
} from '@/views/components/views/dashboard/UploadFileTable.vue';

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

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
});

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
    return file.size <= MAX_FILE_SIZE;
  });
  res = res.splice(0, 100);
  res = res.filter((file: File) => {
    return file.name.split('.').pop()?.toLocaleLowerCase() == 'pdf';
  });

  files.value.splice(0);
  files.value.push(...res);
};

const reset = (): void => {
  files.value.splice(0);
  pdfBlob.value = '';
  selectedPdfDisplayOption.value = 'none';
};

// Task: GCSへのアップロードをフロント側で行ってから、サーバーにfile以外のデータをPOSTする
const createFiles = async (): Promise<void> => {
  if (!files.value.length) {
    return;
  }
  isUploading.value = true;
  const requestUnit = 6;

  const requestLength = Math.ceil(files.value.length / requestUnit);

  const ps = Parallel();
  for (let i = 0; i < requestLength; i++) {
    ps.add(
      new Promise((resolve) => {
        dispatchCreateCompanySdses(store, {
          companyId: store.state.main.company.uuid,
          form: {
            sdses: files.value.slice(i * requestUnit, (i + 1) * requestUnit),
            note: '',
          },
        });
        resolve(i);
      })
    );
    await ps.wait(3);
  }

  await ps.all();

  commitAddNotification(store, {
    content:
      'SDSファイルを受け付けました。結果が表示されるまで少々お待ちください。',
    color: 'success',
  });

  router.push({ name: 'sdsList' });
  isUploading.value = false;
};

onMounted((): void => {
  input.value;
});
</script>
