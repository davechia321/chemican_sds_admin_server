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
        <div class="content-subtitle">SDS名：{{ fileName }}</div>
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
      <div class="wrap-container d-flex flex-row" v-if="data">
        <div class="row">
          <div class="col">
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">
                  1. 化学物質等及び会社情報 化学物質等及び会社情報
                </div>
              </v-card-text>
              <SdsTableSection1
                :data="d"
                :isEditing="isEditing"
                v-for="(d, i) in data.section1"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">2. 危険有害性の要約</div>
              </v-card-text>
              <SdsTableSection2 :data="data.section2" :isEditing="isEditing" />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">3. 組成及び成分情報</div>
              </v-card-text>
              <SdsTableSection3
                :data="d"
                :isEditing="isEditing"
                v-for="(d, i) in data.section3"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">9. 物理的及び化学的性質</div>
              </v-card-text>
              <SdsTableSection9 :data="data.section9" :isEditing="isEditing" />
            </v-card>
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
              :pdf="pdf"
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
import { ref, computed } from 'vue';

import { pdfDisplayOptions } from '@/lib/formItem';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableSection1 from '@/views/components/views/dashboard/SdsTableSection1.vue';
import SdsTableSection2 from '@/views/components/views/dashboard/SdsTableSection2.vue';
import SdsTableSection3 from '@/views/components/views/dashboard/SdsTableSection3.vue';
import SdsTableSection9 from '@/views/components/views/dashboard/SdsTableSection9.vue';

defineProps({
  showSdsDetailView: {
    type: Boolean,
    defalt: false,
  },
  pdf: {
    type: String,
    default: '',
  },
  fileName: {
    type: String,
  },
  publishedAt: {
    type: String,
  },
  data: {
    type: Object,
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
