<template>
  <v-navigation-drawer :value="showSdsDetailView" absolute right width="70%">
    <v-toolbar elevation="0">
      <v-btn icon @click="closeSdsDetail">
        <v-icon>mdi-close</v-icon>
      </v-btn>
      <v-toolbar-title class="content-title">
        <span v-if="isEditing">SDS編集</span>
        <span v-else>SDS詳細</span>
      </v-toolbar-title>
      <v-btn icon>
        <v-icon>mdi-chevron-left</v-icon>
      </v-btn>
      <v-btn icon>
        <v-icon>mdi-chevron-right</v-icon>
      </v-btn>
      <v-spacer></v-spacer>
      <div>最終更新日時: 2022/6/25 16:52</div>
      <div v-if="isEditing">
        <v-btn elevation="0" color="error" class="ml-3" @click="endEdit"
          >キャンセル</v-btn
        >
        <v-btn elevation="0" color="primary" class="ml-3" @click="endEdit"
          >保存</v-btn
        >
      </div>
      <div v-else>
        <v-btn elevation="0" color="error" class="ml-3">削除</v-btn>
        <v-btn elevation="0" color="primary" class="ml-3" @click="startEdit">
          編集
        </v-btn>
      </div>
    </v-toolbar>
    <v-divider></v-divider>

    <div
      class="main-container d-flex flex-column pt-3 sds-detail-attach fill-height"
    >
      <div class="d-flex flex-row align-center wrap-container pb-5">
        <div class="content-subtitle">SDS名：{{ sdsName }}</div>
        <v-spacer></v-spacer>
        <div
          class="d-flex flex-row align-center text-center pdf-display-selector"
        >
          <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
          <v-select
            :disabled="isEditing"
            class="custom-form-item overflow-visible"
            :items="pdfDisplayOptions"
            item-text="name"
            item-value="value"
            v-model="selectedPdfDisplayDetailViewOption"
            hide-details
            dense
            outlined
            label=""
          >
          </v-select>
        </div>
      </div>
      <div class="wrap-container d-flex flex-row">
        <div class="row">
          <div class="col">
            <template v-for="(detail, index) in details">
              <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
                <v-card-text>
                  <div class="content-subtitle">{{ detail.title }}</div>
                </v-card-text>
                <SdsTable
                  :sdsDataDetailItems="detail.items"
                  :isEditing="isEditing"
                />
              </v-card>
            </template>
          </div>
          <div
            v-bind:class="{
              'd-none': selectedPdfDisplayDetailViewOption === 'none',
              'col-6': selectedPdfDisplayDetailViewOption === 'default',
              'col-4': selectedPdfDisplayDetailViewOption === 'min',
              'col-8': selectedPdfDisplayDetailViewOption === 'max',
            }"
          >
            <PdfViewer
              v-if="selectedPdfDisplayDetailViewOption != 'none'"
              :pdf="pdfArrayBuffer"
              :pdpageScalefApp="pdpageScalefApp"
            >
            </PdfViewer>
          </div>
        </div>
      </div>
    </div>
  </v-navigation-drawer>
</template>

<script setup lang="ts">
import { ref, PropType, computed } from 'vue';

import { pdfDisplayOptions } from '@/lib/formItem';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTable, {
  SdsDataDetail,
} from '@/views/components/views/dashboard/SdsTable.vue';

defineProps({
  showSdsDetailView: {
    type: Boolean,
    defalt: false,
  },
  pdfArrayBuffer: {
    type: ArrayBuffer,
    default: null,
  },
  id: {
    type: String,
  },
  sdsName: {
    type: String,
  },
  pdfName: {
    type: String,
  },
  productName: {
    type: String,
  },
  companyName: {
    type: String,
  },
  updatedAt: {
    type: String,
  },
  fileName: {
    type: String,
  },
  check: {
    type: Boolean,
  },
  details: {
    type: Array as PropType<Array<SdsDataDetail>>,
  },
});

const emits = defineEmits<{
  (e: 'update:showSdsDetailView', bool: boolean): void;
}>();

let isEditing = ref<boolean>(false);
const selectedPdfDisplayDetailViewOption = ref<string>('none');

const startEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';
  isEditing.value = true;
};

const endEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';
  isEditing.value = false;
};

const closeSdsDetail = () => {
  emits('update:showSdsDetailView', false);
  isEditing.value = false;
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayDetailViewOption.value == 'max'
    ? 'page-width'
    : 'page-fit';
});
</script>
