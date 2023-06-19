<template>
  <v-main class="d-flex flex-row fill-height">
    <v-alert
      v-for="message in alertMessages"
      :key="message"
      type="error"
      dismissible
    >
      {{ message }}
    </v-alert>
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
                  パスワードで保護されたPDFファイルは解析することができません。
                  パスワード保護を解除した上でアップロードしてください。
                </li>
                <li>PDFは複数枚まとめて(上限50枚まで)アップロードできます。</li>
              </ul>
              <div class="text-h5 text-left my-5">
                詳細は<a :href="helpPageUrl" target="_blank">使い方ガイド</a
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
              style="width: 150px"
              class="mr-2 mb-2"
              text="キャンセル"
              @click="reset"
              :isLoading="isUploading"
            />
            <BaseButtonSubmit
              style="width: 150px"
              class="mb-2"
              text="登録"
              @click="createFiles"
              :isLoading="isUploading"
            />
          </div>
          <div v-if="isUploading" class="text-body1 text-left my-2">
            {{ uploaded }} / {{ files.length }}件のファイルアップロード中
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

      <v-dialog :value="uploadDialog" width="550">
        <v-card>
          <v-card-title class="text-h5 lighten-2">
            （エラー）ファイルをご確認ください
          </v-card-title>

          <v-card-text>
            <p>
              アップロードできるファイル容量は、1ファイルあたり最大10MBです。
              <br />アップロードできるファイル数の上限は50枚までです。
            </p>
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="closeUploadDialog">
              キャンセル
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { CreateCompanySdsRequestUnit } from '@/interfaces/api/general/company';
import { MAX_FILE_SIZE } from '@/lib/constant';
import { pdfDisplayOptions } from '@/lib/formItem';
import { SYMBOL_REGEX } from '@/lib/regex';
import router from '@/router';
import { store } from '@/store/index';
import {
dispatchCreateCompanySdses,
dispatchGetCompanySdsesCount,
dispatchGetGcsSignedUrl,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import {
commitAddNotification,
commitSetCompany,
} from '@/store/main/mutations';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import UploadFileTable, {
UploadFile,
} from '@/views/components/views/dashboard/UploadFileTable.vue';
import UUID from 'uuidjs';
import { computed, onMounted, reactive, ref } from 'vue';

const helpPageUrl = process.env.VUE_APP_SERVICE_HELP_DOCUMENT;
const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref<string>('');
const files = ref<Array<File>>([]);
const fileMetas = ref<Array<CreateCompanySdsRequestUnit>>([]);
const input = ref<null | HTMLInputElement>(null);
const isUploading = ref<boolean>(false);
const uploaded = ref<number>(0);
const pdfFile = reactive<UploadFile>({
  lastModified: 0,
  lastModifiedDate: {},
  size: 0,
  name: '',
  type: '',
  webkitRelativePath: '',
});
const uploadDialog = ref<boolean>(false);
const alertMessages = ref<Array<string>>([]);
const alertVisible = ref<boolean>(false);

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

const renameFile = (file): File => {
  const fileName = file.name;
  const extension = fileName.split('.').pop();
  const fileNameWithoutExtension = fileName.replace(/\.[^/.]+$/, '');
  const newFileName = `${fileNameWithoutExtension.replace(
    SYMBOL_REGEX,
    '_'
  )}.${extension}`;
  const renamedFile = new File([file], newFileName, { type: file.type });
  return renamedFile;
};

const isPDFEncrypted = (file: File): Promise<boolean> => {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = function () {
      const files = new Blob([reader.result], { type: 'application/pdf' });
      const fileReader = new FileReader();
      fileReader.onload = function () {
        const fileContent = fileReader.result as string;
        const isEncrypted = fileContent.includes('Encrypt');
        resolve(isEncrypted);
      };
      fileReader.onerror = function (error) {
        reject(error);
      };
      fileReader.readAsText(files);
    };
    reader.onerror = function (error) {
      reject(error);
    };
    reader.readAsArrayBuffer(file);
  });
};

const selectFile = async (e): Promise<void> => {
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
    // アップロードバイト上限
    if (file.size > MAX_FILE_SIZE) return showUploadDialog();
    return file.size <= MAX_FILE_SIZE;
  });

  //  アップロード数上限
  if (res.length > 50) return showUploadDialog();
  res = res.filter((file: File) => {
    return file.name.split('.').pop()?.toLocaleLowerCase() == 'pdf';
  });

  // PDFが暗号化されているかどうかを確認する
  alertVisible.value = false;
  alertMessages.value = [];
  for (const file of res) {
    try {
      const isEncrypted = await isPDFEncrypted(file);
      if (isEncrypted) {
        alertMessages.value.push(
          `${file.name} はパスワードで保護されています。`
        );
      }
    } catch (error) {
      console.error(`Failed to check ${file.name}`, error);
    }
  }

  if (alertMessages.value.length > 0) {
    alertVisible.value = true;
    return;
  }

  // ファイル名に使用できない文字をアンダーバーに置き換える
  res = res.map((file: File) => {
    return renameFile(file);
  });

  const metas: Array<CreateCompanySdsRequestUnit> = res.map((file: File) => {
    const timestamp = Math.floor(Date.now() / 1000);
    const filename = file.name;

    const obj: CreateCompanySdsRequestUnit = {
      sds_uuid: UUID.generate(),
      filename: filename,
      timestamp: timestamp,
      upload_filename: `${timestamp}.${filename}`,
      gcs_signed_url: '',
      note: '',
    };
    return obj;
  });
  files.value.splice(0);
  files.value.push(...res);
  fileMetas.value.splice(0);
  fileMetas.value.push(...metas);
};

const showUploadDialog = () => {
  uploadDialog.value = true;
};

const closeUploadDialog = () => {
  uploadDialog.value = false;
};

const reset = (): void => {
  files.value.splice(0);
  pdfBlob.value = '';
  selectedPdfDisplayOption.value = 'none';
};

const createFiles = async () => {
  if (!files.value.length) {
    return;
  }
  isUploading.value = true;
  try {
    const res: any = await dispatchGetGcsSignedUrl(store, {
      companyId: store.state.main.company.uuid,
      sdsList: fileMetas.value,
    });
    const gcsPromises = files.value.map((file, index) => {
      return new Promise(async (resolve) => {
        const body = files.value[index];
        const url: any = res.data[index].gcs_signed_url;
        const metadata = res.data[index];
        await fetch(url, {
          headers: {
            'x-goog-meta-sds_uuid': metadata.sds_uuid,
            'x-goog-meta-timestamp': metadata.timestamp,
            'x-goog-meta-company_id': store.state.main.company.uuid,
          },
          method: 'PUT',
          body: body,
        });
        resolve(uploaded.value++);
      });
    });
    await Promise.all(gcsPromises);
    await dispatchCreateCompanySdses(store, {
      companyId: store.state.main.company.uuid,
      sdsList: fileMetas.value,
    });
    commitAddNotification(store, {
      content:
        'SDSファイルを受け付けました。結果が表示されるまで少々お待ちください。',
      color: 'success',
    });
    router.push({ name: 'sdsList' });
  } catch (e) {
    console.log(e);
  } finally {
    isUploading.value = false;
  }
};

const fetchCompanySdsesCount = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
    keywordList: [],
  });
  if (res) {
    commitSetCompany(store, {
      ...readCompany(store),
      uploaded_file_number: res.data.total,
    });
  }
};

onMounted((): void => {
  input.value;
  fetchCompanySdsesCount();
});
</script>
