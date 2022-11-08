<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row align-center">
        <v-text-field
          class="custom-form-item"
          label="◯◯◯で検索"
          prepend-inner-icon="mdi-magnify"
          single-line
          outlined
          hide-details
          dense
          autocomplete="off"
        >
        </v-text-field>
        <v-btn class="ml-5 custom-form-item" outlined>
          <v-icon left> mdi-filter-outline </v-icon>
          詳細検索
        </v-btn>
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
      <div class="d-flex flex-row text-body-2 pt-3">
        チェックボックスを選択後に表示されるCSVダウンロードボタンをクリックすると、
        SDSデータをCSVダウンロードできます。
      </div>
      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <CompanyFileTable
            class="mt-2"
            :pageLength="1"
            :page="1"
            :safetyDataSheets="safetyDataSheets"
            :allSdsCheck.sync="allSdsCheck"
            @showSdsDetail="showSdsDetail"
            @showPdf="showPdf"
          />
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
            :fileName="sdsDetailItem.fileName"
            :pdpageScalefApp="pdpageScalefApp"
          />
        </div>
      </div>
    </div>

    <SdsTableDrawer
      v-if="showSdsDetailView"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdfArrayBuffer="pdfBlob"
      :id="sdsDetailItem.id"
      :sdsName="sdsDetailItem.sdsName"
      :pdfName="sdsDetailItem.pdfName"
      :productName="sdsDetailItem.productName"
      :companyName="sdsDetailItem.companyName"
      :updatedAt="sdsDetailItem.updatedAt"
      :fileName="sdsDetailItem.fileName"
      :check="sdsDetailItem.check"
      :details="sdsDetailItem.details"
    />

    <BottomSheet :selectedSds="sdsSelectedBottomSheetCheckedSum" />
  </v-main>
</template>

<script setup lang="ts">
import axios from 'axios';
import { computed, reactive, ref, watch } from 'vue';

import { pdfDisplayOptions } from '@/lib/formItem';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanyFileTable, {
  CompanyFile,
} from '@/views/components/views/dashboard/CompanyFileTable.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';

const allSdsCheck = ref<boolean>(false);
const showSdsDetailView = ref<boolean>(false);
const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref(new ArrayBuffer(0));

watch(allSdsCheck, (next, prev) => {
  safetyDataSheets.value.forEach((row) => (row.check = next));
});

const sdsSelectedBottomSheetCheckedSum = computed((): number => {
  return safetyDataSheets.value.filter((row) => row.check === true).length;
});

const sdsDetailItem = reactive<CompanyFile>({
  id: '',
  sdsName: '',
  pdfName: '',
  productName: '',
  companyName: '',
  updatedAt: '',
  fileName: '',
  check: false,
  details: [],
});

const bindSdsData = (item: any): void => {
  sdsDetailItem.id = item.id;
  sdsDetailItem.sdsName = item.sdsName;
  sdsDetailItem.pdfName = item.pdfName;
  sdsDetailItem.productName = item.productName;
  sdsDetailItem.companyName = item.companyName;
  sdsDetailItem.updatedAt = item.updatedAt;
  sdsDetailItem.fileName = item.fileName;
  sdsDetailItem.check = item.check;
  sdsDetailItem.details = item.details;
};

const showSdsDetail = async (item): Promise<void> => {
  await fetchPdfData(item.fileName);

  bindSdsData(item);
  selectedPdfDisplayOption.value = 'none';
  showSdsDetailView.value = true;
};

const showPdf = async (item): Promise<void> => {
  await fetchPdfData(item.fileName);

  selectedPdfDisplayOption.value = 'max';
  showSdsDetailView.value = false;
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
});

const fetchPdfData = async (fileName?: string): Promise<void> => {
  if (fileName) {
    const res = await axios({
      url: fileName,
      method: 'GET',
      responseType: 'arraybuffer',
    });
    pdfBlob.value = res.data;
  }
};
// ----------------

const safetyDataSheets = ref<CompanyFile[]>([
  {
    id: 'id0001',
    sdsName: '5146846548465',
    pdfName: 'dagawie3ahrop',
    productName: '高純度アンモニアガス',
    companyName: '◯◯◯株式会社',
    updatedAt: '2022-10-03T06:40:48.580289',
    fileName: '/sample_edit.pdf',
    check: false,
    details: [
      {
        title: '1.化学物質等及び会社情報',
        items: [
          { type: 'text', title: '商品名・製品名', text: 'XXXXX商品' },
          { type: 'text', title: '製造会社名', text: '◯◯◯◯◯会社' },
          {
            type: 'text',
            title: '製造会社住所',
            text: 'じゅうしょ住所じゅうしょ',
          },
          {
            type: 'label',
            title: 'GHSラベル',
            text: 'data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAABgAAAAYCAYAAADgdz34AAAABHNCSVQICAgIfAhkiAAAAAlwSFlzAAAApgAAAKYB3X3/OAAAABl0RVh0U29mdHdhcmUAd3d3Lmlua3NjYXBlLm9yZ5vuPBoAAANCSURBVEiJtZZPbBtFFMZ/M7ubXdtdb1xSFyeilBapySVU8h8OoFaooFSqiihIVIpQBKci6KEg9Q6H9kovIHoCIVQJJCKE1ENFjnAgcaSGC6rEnxBwA04Tx43t2FnvDAfjkNibxgHxnWb2e/u992bee7tCa00YFsffekFY+nUzFtjW0LrvjRXrCDIAaPLlW0nHL0SsZtVoaF98mLrx3pdhOqLtYPHChahZcYYO7KvPFxvRl5XPp1sN3adWiD1ZAqD6XYK1b/dvE5IWryTt2udLFedwc1+9kLp+vbbpoDh+6TklxBeAi9TL0taeWpdmZzQDry0AcO+jQ12RyohqqoYoo8RDwJrU+qXkjWtfi8Xxt58BdQuwQs9qC/afLwCw8tnQbqYAPsgxE1S6F3EAIXux2oQFKm0ihMsOF71dHYx+f3NND68ghCu1YIoePPQN1pGRABkJ6Bus96CutRZMydTl+TvuiRW1m3n0eDl0vRPcEysqdXn+jsQPsrHMquGeXEaY4Yk4wxWcY5V/9scqOMOVUFthatyTy8QyqwZ+kDURKoMWxNKr2EeqVKcTNOajqKoBgOE28U4tdQl5p5bwCw7BWquaZSzAPlwjlithJtp3pTImSqQRrb2Z8PHGigD4RZuNX6JYj6wj7O4TFLbCO/Mn/m8R+h6rYSUb3ekokRY6f/YukArN979jcW+V/S8g0eT/N3VN3kTqWbQ428m9/8k0P/1aIhF36PccEl6EhOcAUCrXKZXXWS3XKd2vc/TRBG9O5ELC17MmWubD2nKhUKZa26Ba2+D3P+4/MNCFwg59oWVeYhkzgN/JDR8deKBoD7Y+ljEjGZ0sosXVTvbc6RHirr2reNy1OXd6pJsQ+gqjk8VWFYmHrwBzW/n+uMPFiRwHB2I7ih8ciHFxIkd/3Omk5tCDV1t+2nNu5sxxpDFNx+huNhVT3/zMDz8usXC3ddaHBj1GHj/As08fwTS7Kt1HBTmyN29vdwAw+/wbwLVOJ3uAD1wi/dUH7Qei66PfyuRj4Ik9is+hglfbkbfR3cnZm7chlUWLdwmprtCohX4HUtlOcQjLYCu+fzGJH2QRKvP3UNz8bWk1qMxjGTOMThZ3kvgLI5AzFfo379UAAAAASUVORK5CYII=',
          },
        ],
      },
      {
        title: '2.危険有害性の要約',
        items: [
          { type: 'text', title: 'GHS分類', text: 'XXXXX' },
          { type: 'text', title: 'GHSラベル', text: '◯◯◯◯◯' },
          { type: 'text', title: 'GHSラベル', text: '◯◯◯◯◯' },
        ],
      },
    ],
  },
  {
    id: 'id0002',
    sdsName: '6146821548465',
    pdfName: 'boimawrbd',
    productName: 'ポリクロロロビフェニル',
    companyName: '◯◯◯株式会社',
    updatedAt: '2002-10-03T06:40:48.580289',
    fileName: '/sample2.pdf',
    check: false,
    details: [
      {
        title: '1.化学物質等及び会社情報',
        items: [
          { type: 'text', title: '2商品名・製品名', text: '2XXXXX商品' },
          { type: 'text', title: '2製造会社名', text: '2◯◯◯◯◯会社' },
          {
            type: 'text',
            title: '2製造会社住所',
            text: '2じゅうしょ住所じゅうしょ',
          },
          { type: 'text', title: '2製造会社連絡先', text: '92345678901' },
        ],
      },
      {
        title: '2.危険有害性の要約',
        items: [
          { type: 'text', title: '2GHS分類', text: 'XXXXX' },
          { type: 'text', title: '2GHSラベル', text: '◯◯◯◯◯' },
        ],
      },
    ],
  },
  {
    id: 'id0003',
    sdsName: '91068000018461',
    pdfName: 'wepojsdagmaorg',
    productName: 'PBC129とPBC8122の混合',
    companyName: '◯◯◯株式会社',
    updatedAt: '2002-10-03T06:40:48.580289',
    fileName: '/sample_edit.pdf',
    check: false,
    details: [],
  },
  {
    id: 'id0004',
    sdsName: '70168815484622',
    pdfName: 'oe3hoir49',
    productName: 'PBC129とPBC8122の混合',
    companyName: '◯◯◯株式会社',
    updatedAt: '2002-10-03T06:40:48.580289',
    fileName: '/sample2.pdf',
    check: false,
    details: [],
  },
  {
    id: 'id0005',
    sdsName: '10168295709465',
    pdfName: 'wepojsdagmaorg',
    productName: 'PBC129とPBC8122の混合',
    companyName: '◯◯◯株式会社',
    updatedAt: '2002-10-03T06:40:48.580289',
    fileName: '/sample_edit.pdf',
    check: false,
    details: [],
  },
]);
</script>
