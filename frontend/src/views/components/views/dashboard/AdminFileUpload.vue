<template>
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
        <div v-if="!!companyFile.uuid" class="ma-5">
          <div>ID：{{ companyFile.id }}</div>
          <div>
            PDF名：<span
              class="primary--text text-decoration-underline"
              style="cursor: pointer"
              @click="
                emits(
                  'downloadSds',
                  companyFile.uuid,
                  companyFile.company_id,
                  companyFile.name
                )
              "
              ><v-icon class="mr-3">mdi-file-document-outline</v-icon
              >{{ companyFile.name }}</span
            >
          </div>
          <div>
            担当者名：
            {{
              companyFile.assistant_logs.length
                ? companyFile.assistant_logs[0].user.name
                : ''
            }}
          </div>
          <div>
            ステータス：{{
              StatusId.fromStatusId(companyFile.status_id).adminText
            }}
          </div>
          <div>作業開始日：{{ formatToDate(companyFile.created_at) }}</div>
          <div>
            作業締切：<span
              :class="remainingDateWarning(companyFile.created_at)"
              >{{ remainingDate(companyFile.created_at) }}</span
            >
          </div>
        </div>
        <div class="text-body1 text-left ma-5">
          このPDFのテンプレートは<a :href="templateUrl" target="_blank"
            >こちら</a
          >からダウンロードしてください。
        </div>
      </v-card-text>
    </v-card>

    <div v-if="!uploadAreaShow" class="mt-5">
      <v-btn
        @click="emits('uploadAreaShowToggle')"
        color="red"
        class="mx-3 white--text"
        >修正Excelをアップロードする</v-btn
      >
      <div class="red--text ma-3">
        ※
        基本的には修正Excelの再アップロードしないようお願いします。GoodMoneyger担当者の指示があった場合のみ、再アップロードしてください。
      </div>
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
            <v-icon large color="primary">mdi-file-document-outline</v-icon>
            ここにドラッグ&ドロップ
          </div>

          <div class="text-body1 text-center my-2">または</div>

          <div class="text-body1 text-center my-2">
            <v-icon large color="primary">mdi-arrow-up-circle-outline</v-icon>
            ファイルを選択してアップロード
          </div>
        </v-card-text>
      </v-card>
    </div>
    <div class="text-body1 text-left font-weight-bold mt-4" v-if="files.length">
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
        class="mr-2"
        @click="emits('postExcel')"
        :isLoading="isUploading"
      />
      <BaseButtonSubmit
        width="20%"
        text="8章のデータを更新する"
        @click="emits('updateSection8')"
        :isLoading="isUploading"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, PropType, ref } from 'vue';

import { StatusId } from '@/lib/enum';
import {
  formatToDate,
  remainingDate,
  remainingDateWarning,
} from '@/lib/formatter';
import { MAX_FILE_SIZE } from '@/lib/constant';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import { CompanySds } from '@/views/components/views/dashboard/CompanySdsTable.vue';
import UploadFileTable from '@/views/components/views/dashboard/UploadFileTable.vue';

defineProps({
  files: {
    type: Array as PropType<Array<File>>,
    default: () => [],
  },
  uploadAreaShow: {
    type: Boolean,
    default: true,
  },
  isUploading: {
    type: Boolean,
    default: true,
  },
  companyFile: {
    type: Object as () => CompanySds,
    default: () => ({
      uuid: '',
      id: 0,
      country: '',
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
    }),
  },
});
const isLoading = ref<boolean>(false);
const showData = ref<boolean>(false);
const templateUrl = process.env.VUE_APP_UPLOAD_EXCEL_TEMPLATE;
const input = ref<null | HTMLInputElement>(null);

const emits = defineEmits<{
  (e: 'update:files', d: Array<File>): void;
  (e: 'uploadAreaShowToggle'): void;
  (e: 'postExcel'): void;
  (e: 'updateSection8'): void;
  (e: 'downloadSds', sdsId: string, companyId: string, fileName: string): void;
}>();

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
  res = res.filter((file: File) => {
    return file.name.split('.').pop() == 'xlsx';
  });

  emits('update:files', res);
};

const reset = (): void => {
  emits('update:files', []);
};

onMounted((): void => {
  input.value;
});
</script>
