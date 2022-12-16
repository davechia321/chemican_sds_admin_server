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

      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <CompanyFileTable
            class="mt-2"
            :pageLength="1"
            :page="1"
            :safetyDataSheets="companyFiles"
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
            :fileName="sdsDetailItem.name"
            :pdpageScalefApp="pdpageScalefApp"
          >
          </PdfViewer>
        </div>
      </div>
    </div>

    <SdsTableDrawer
      v-if="showSdsDetailView"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :statusId.sync="sdsDetailItem.sds.status_id"
      :publishedAt.sync="sdsDetailItem.sds.published_at"
      :revisedAt.sync="sdsDetailItem.sds.revised_at"
      :updatedAt="sdsDetailItem.sds.updated_at"
      :fileName.sync="sdsDetailItem.sds.name"
      :check="sdsDetailItem.sds.check"
      :data.sync="sdsDetailItem.sds.data"
      :companyName.sync="sdsDetailItem.sds.company_name"
      :productName.sync="productName"
      :note.sync="sdsDetailItem.sds.note"
      :hasPrevSds="hasPrevSds"
      :hasNextSds="hasNextSds"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanyFile="updateCompanyFile(sdsDetailItem.uuid, sdsDetailItem)"
      @deleteCompanyFile="deleteCompanyFile(sdsDetailItem.uuid)"
    />

    <BottomSheet
      :selectedSds="sdsSelectedBottomSheetCheckedSum"
      @delete="deleteCompanyFiles"
      @download="downloadSelectedData"
      isDownloadable
    />
  </v-main>
</template>

<script setup lang="ts">
import { computed, reactive, ref, watch, onMounted } from 'vue';

import {
  dispatchGetCompanyFiles,
  dispatchGetCompanyFilesCount,
  dispatchGetCompanyFileData,
  dispatchDeleteCompanyFiles,
  dispatchUpdateCompanyFile,
} from '@/store/main/actions';
import { commitSetCompany } from '@/store/main/mutations';
import { readCompany } from '@/store/main/getters';
import { store } from '@/store/index';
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
const pdfBlob = ref<string>('');
const companyFiles = ref<CompanyFile[]>([]);

watch(allSdsCheck, (next, prev) => {
  companyFiles.value.forEach((row) => (row.sds.check = next));
});

const sdsSelectedBottomSheetCheckedSum = computed((): number => {
  return companyFiles.value.filter((row) => row.sds.check === true).length;
});

const sdsDetailItem = reactive<CompanyFile>({
  id: 1,
  uuid: '5bcee672-8a7b-4c69-8929-7d7653adfa59',
  country: null,
  name: 'ethanol.pdf',
  note: 'メモ',
  company_id: '9b0186d2-26fc-4dc8-833d-14904d31610e',
  status_id: 10000,
  user_id: '09c94b5b-feb4-430f-b1e5-aa18c7587e17',
  check: false,
  timestamp: 1560000000,
  published_at: '2022-10-03T06:40:48.580289',
  revised_at: '2022-10-03',
  created_at: '2022-10-03T06:40:48.580289',
  updated_at: '2022-10-03T06:40:48.580289',
  deleted_at: null,
  sds: {
    id: 1091,
    uuid: 'ad6d466f-66e0-4b2b-bc0a-cd714924a44c',
    name: 'document.pdf',
    company_name: '株式会社架空',
    status_id: 20000,
    data: [],
    timestamp: 1671151105,
    note: '',
    file_id: '5bcee672-8a7b-4c69-8929-7d7653adfa59',
    company_id: '9b0186d2-26fc-4dc8-833d-14904d31610e',
    updated_by: 'ed0ac181-d367-4a38-8d25-11dc12420986',
    published_at: null,
    revised_at: null,
    created_at: '2022-10-03T06:40:48.580289',
    updated_at: '2022-10-03T06:40:48.580289',
    deleted_at: null,
  },
});

const bindSdsData = (item: any): void => {
  sdsDetailItem.uuid = item.uuid;
  sdsDetailItem.country = item.country;
  sdsDetailItem.name = item.name;
  sdsDetailItem.note = item.note;
  sdsDetailItem.company_id = item.company_id;
  sdsDetailItem.status_id = item.status_id;
  sdsDetailItem.user_id = item.user_id;
  sdsDetailItem.check = item.check;
  sdsDetailItem.timestamp = item.timestamp;
  sdsDetailItem.published_at = item.published_at;
  sdsDetailItem.revised_at = item.revised_at;
  sdsDetailItem.created_at = item.created_at;
  sdsDetailItem.updated_at = item.updated_at;
  sdsDetailItem.deleted_at = item.deleted_at;
  sdsDetailItem.check = item.check;

  sdsDetailItem.sds.id = item.sds.id;
  sdsDetailItem.sds.uuid = item.sds.uuid;
  sdsDetailItem.sds.company_name = item.sds.company_name;
  sdsDetailItem.sds.updated_by = item.sds.updated_by;
  sdsDetailItem.sds.timestamp = item.sds.timestamp;
  sdsDetailItem.sds.note = item.sds.note;
  sdsDetailItem.sds.status_id = item.sds.status_id;
  sdsDetailItem.sds.file_id = item.sds.file_id;
  sdsDetailItem.sds.company_id = item.sds.company_id;
  sdsDetailItem.sds.data = item.sds.data;
  sdsDetailItem.sds.published_at = item.sds.published_at;
  sdsDetailItem.sds.revised_at = item.sds.revised_at;
  sdsDetailItem.sds.created_at = item.sds.created_at;
  sdsDetailItem.sds.updated_at = item.sds.updated_at;
  sdsDetailItem.sds.deleted_at = item.sds.deleted_at;
};

// product_nameモデルができるまでの仮置き
const productName = ref('test');

const currentIndex = ref(0);
const hasPrevSds = computed((): boolean => {
  return currentIndex.value > 0;
});

const hasNextSds = computed((): boolean => {
  return currentIndex.value < companyFiles.value.length - 1;
});

const showPrevSds = async (): Promise<void> => {
  const index = currentIndex.value - 1;

  showSdsDetail(companyFiles.value[index], index);
};

const showNextSds = async (): Promise<void> => {
  const index = currentIndex.value + 1;

  showSdsDetail(companyFiles.value[index], index);
};

const showSdsDetail = async (item: any, index: number): Promise<void> => {
  await fetchPdfData(item.uuid);

  bindSdsData(item);
  selectedPdfDisplayOption.value = 'none';
  showSdsDetailView.value = true;
  currentIndex.value = index;
};

const showPdf = async (item): Promise<void> => {
  await fetchPdfData(item.uuid);

  selectedPdfDisplayOption.value = 'max';
  showSdsDetailView.value = false;
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
});

const fetchPdfData = async (fileUuid: string): Promise<void> => {
  const res = await dispatchGetCompanyFileData(store, {
    companyId: store.state.main.company.uuid,
    fileUuid: fileUuid,
  });
  if (res) {
    pdfBlob.value = `data:application/pdf;base64,${res.data.data}`;
  }
};

const fetchCompanyFiles = async (): Promise<void> => {
  companyFiles.value.splice(0);

  const res = await dispatchGetCompanyFiles(store, {
    companyId: store.state.main.company.uuid,
  });
  if (res) {
    companyFiles.value.push(
      ...res.data.files.map((x) => {
        return { ...x, sds: { ...x.sds, check: false } };
      })
    );
  }
};

const fetchCompanyFilesCount = async (): Promise<void> => {
  const res = await dispatchGetCompanyFilesCount(store, {
    companyId: store.state.main.company.uuid,
  });
  if (res) {
    commitSetCompany(store, {
      ...readCompany(store),
      uploaded_file_number: res.data.total,
    });
  }
};

const deleteCompanyFile = async (fileUuid: string): Promise<void> => {
  const res = await dispatchDeleteCompanyFiles(store, {
    companyId: store.state.main.company.uuid,
    form: {
      file_uuid_list: [fileUuid],
    },
  });
  if (res) {
    await fetchCompanyFiles();
    await fetchCompanyFilesCount();
  }
};

const deleteCompanyFiles = async (): Promise<void> => {
  const checkedFileList = companyFiles.value.filter(
    (row) => row.sds.check === true
  );

  const res = await dispatchDeleteCompanyFiles(store, {
    companyId: store.state.main.company.uuid,
    form: {
      file_uuid_list: checkedFileList.map((x) => x.uuid),
    },
  });
  if (res) {
    await fetchCompanyFiles();
    await fetchCompanyFilesCount();
  }
};

const updateCompanyFile = async (
  fileId: string,
  data: CompanyFile
): Promise<void> => {
  const res = await dispatchUpdateCompanyFile(store, {
    companyId: store.state.main.company.uuid,
    fileId: fileId,
    form: {
      name: data.sds.name,
      note: data.sds.note,
      status_id: data.sds.status_id,
      company_name: data.sds.company_name,
      data: JSON.stringify(data.sds.data),
      published_at: data.sds.published_at,
      revised_at: data.sds.revised_at,
    },
  });
  if (res) {
    await fetchCompanyFiles();
    await fetchCompanyFilesCount();
  }
};

const downloadSelectedData = (): void => {
  const checkedFileList = companyFiles.value.filter(
    (row) => row.sds.check === true
  );

  for (let file of checkedFileList) {
    let csvContent = '';

    let rowData = `Label,Text,Section`;
    csvContent += rowData + '\r\n';

    // @ts-ignore
    file.sds.data.forEach((row) => {
      let rowData = `"${row.label}","${row.text}","${row?.section ?? ''}"`;
      csvContent += rowData + '\r\n';
    });
    var blob = new Blob([csvContent], { type: 'text/csv' }); //配列に上記の文字列(str)を設定
    var link = document.createElement('a');
    link.href = URL.createObjectURL(blob);
    link.download = `${file.name.split('.')[0]}.csv`;
    link.click();
  }
};

onMounted(async (): Promise<void> => {
  await fetchCompanyFiles();
  await fetchCompanyFilesCount();
});
</script>
