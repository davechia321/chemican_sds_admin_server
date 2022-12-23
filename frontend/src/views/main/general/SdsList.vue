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
      :statusId.sync="sdsDetailItem.status_id"
      :publishedAt.sync="sdsDetailItem.published_at"
      :revisedAt.sync="sdsDetailItem.revised_at"
      :updatedAt="sdsDetailItem.updated_at"
      :fileName.sync="sdsDetailItem.name"
      :check="sdsDetailItem.check"
      :companyName.sync="sdsDetailItem.company_name"
      :productName.sync="productName"
      :note.sync="sdsDetailItem.note"
      :bomb.sync="sdsDetailItem.sds_section2_ghs.bomb"
      :fire.sync="sdsDetailItem.sds_section2_ghs.fire"
      :fireCircle.sync="sdsDetailItem.sds_section2_ghs.fire_circle"
      :gas.sync="sdsDetailItem.sds_section2_ghs.gas"
      :toxic.sync="sdsDetailItem.sds_section2_ghs.toxic"
      :corrosion.sync="sdsDetailItem.sds_section2_ghs.corrosion"
      :exclamation.sync="sdsDetailItem.sds_section2_ghs.exclamation"
      :health.sync="sdsDetailItem.sds_section2_ghs.health"
      :environment.sync="sdsDetailItem.sds_section2_ghs.environment"
      :unNumber.sync="sdsDetailItem.sds_section14.un_number"
      :hasPrevSds="hasPrevSds"
      :hasNextSds="hasNextSds"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="updateCompanySds(sdsDetailItem.uuid, sdsDetailItem)"
      @deleteCompanySds="deleteCompanySds(sdsDetailItem.uuid)"
    />

    <BottomSheet
      :selectedSds="sdsSelectedBottomSheetCheckedSum"
      @delete="deleteCompanySdses"
      @download="downloadSelectedData"
      isDownloadable
    />
  </v-main>
</template>

<script setup lang="ts">
import { computed, reactive, ref, watch, onMounted } from 'vue';

import {
  dispatchGetCompanySdses,
  dispatchGetCompanySdsesCount,
  dispatchGetCompanySdsData,
  dispatchDeleteCompanySdses,
  dispatchUpdateCompanySds,
} from '@/store/main/actions';
import { commitSetCompany } from '@/store/main/mutations';
import { readCompany } from '@/store/main/getters';
import { store } from '@/store/index';
import { pdfDisplayOptions } from '@/lib/formItem';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanyFileTable, {
  CompanySds,
} from '@/views/components/views/dashboard/CompanyFileTable.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';

const allSdsCheck = ref<boolean>(false);
const showSdsDetailView = ref<boolean>(false);
const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref<string>('');
const companyFiles = ref<CompanySds[]>([]);
const productName = ref('');

watch(allSdsCheck, (next, prev) => {
  companyFiles.value.forEach((row) => (row.check = next));
});

const sdsSelectedBottomSheetCheckedSum = computed((): number => {
  return companyFiles.value.filter((row) => row.check === true).length;
});

const sdsDetailItem = reactive<CompanySds>({
  id: 1091,
  uuid: 'ad6d466f-66e0-4b2b-bc0a-cd714924a44c',
  name: 'document.pdf',
  company_name: '株式会社架空',
  status_id: 20000,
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
  sds_section2_ghs: {
    id: 0,
    sds_id: '',
    bomb: false,
    fire: false,
    fire_circle: false,
    gas: false,
    toxic: false,
    corrosion: false,
    exclamation: false,
    health: false,
    environment: false,
    created_at: '2022-10-03T06:40:48.580289',
    updated_at: '2022-10-03T06:40:48.580289',
    deleted_at: null,
  },
  sds_section2_ghs_reproductive_toxicities: [],
  sds_section2_ghs_toxicity_single_exposure: [],
  sds_section2_ghs_toxicity_repeated_exposure: [],
  sds_products: [],
  sds_section14: {
    id: 0,
    sds_id: '',
    un_number: '',
    created_at: '2022-10-03T06:40:48.580289',
    updated_at: '2022-10-03T06:40:48.580289',
    deleted_at: null,
  },
});

const bindSdsData = (item: any): void => {
  sdsDetailItem.check = item.check;

  sdsDetailItem.id = item.id;
  sdsDetailItem.uuid = item.uuid;
  sdsDetailItem.company_name = item.company_name;
  sdsDetailItem.updated_by = item.updated_by;
  sdsDetailItem.timestamp = item.timestamp;
  sdsDetailItem.note = item.note;
  sdsDetailItem.status_id = item.status_id;
  sdsDetailItem.file_id = item.file_id;
  sdsDetailItem.company_id = item.company_id;
  sdsDetailItem.published_at = item.published_at;
  sdsDetailItem.revised_at = item.revised_at;

  sdsDetailItem.sds_section2_ghs = item.sds_section2_ghs;
  sdsDetailItem.sds_section2_ghs_reproductive_toxicities =
    item.sds_section2_ghs_reproductive_toxicities;
  sdsDetailItem.sds_section2_ghs_toxicity_single_exposure =
    item.sds_section2_ghs_toxicity_single_exposure;
  sdsDetailItem.sds_section2_ghs_toxicity_repeated_exposure =
    item.sds_section2_ghs_toxicity_repeated_exposure;

  sdsDetailItem.sds_section14 = item.sds_section14;

  sdsDetailItem.created_at = item.created_at;
  sdsDetailItem.updated_at = item.updated_at;
  sdsDetailItem.deleted_at = item.deleted_at;

  sdsDetailItem.sds_products = item.sds_products;
};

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
  console.log(item);
  selectedPdfDisplayOption.value = 'max';
  showSdsDetailView.value = false;
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
});

const fetchPdfData = async (fileUuid: string): Promise<void> => {
  const res = await dispatchGetCompanySdsData(store, {
    companyId: store.state.main.company.uuid,
    fileUuid: fileUuid,
  });
  if (res) {
    pdfBlob.value = `data:application/pdf;base64,${res.data.data}`;
  }
};

const fetchCompanySdses = async (): Promise<void> => {
  companyFiles.value.splice(0);

  const res = await dispatchGetCompanySdses(store, {
    companyId: store.state.main.company.uuid,
  });
  if (res) {
    companyFiles.value.push(
      ...res.data.sdses.map((x) => {
        return { ...x, check: false };
      })
    );
  }
};

const fetchCompanySdsesCount = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
  });
  if (res) {
    commitSetCompany(store, {
      ...readCompany(store),
      uploaded_file_number: res.data.total,
    });
  }
};

const deleteCompanySds = async (fileUuid: string): Promise<void> => {
  const res = await dispatchDeleteCompanySdses(store, {
    companyId: store.state.main.company.uuid,
    form: {
      sds_uuid_list: [fileUuid],
    },
  });
  if (res) {
    await fetchCompanySdses();
    await fetchCompanySdsesCount();
  }
};

const deleteCompanySdses = async (): Promise<void> => {
  const checkedFileList = companyFiles.value.filter(
    (row) => row.check === true
  );

  const res = await dispatchDeleteCompanySdses(store, {
    companyId: store.state.main.company.uuid,
    form: {
      sds_uuid_list: checkedFileList.map((x) => x.uuid),
    },
  });
  if (res) {
    await fetchCompanySdses();
    await fetchCompanySdsesCount();
  }
};

const updateCompanySds = async (
  fileId: string,
  data: CompanySds
): Promise<void> => {
  const res = await dispatchUpdateCompanySds(store, {
    companyId: store.state.main.company.uuid,
    fileId: fileId,
    form: {
      name: data.name,
      note: data.note,
      status_id: data.status_id,
      company_name: data.company_name,
      published_at: data.published_at,
      revised_at: data.revised_at,
      bomb: data.sds_section2_ghs.bomb,
      fire: data.sds_section2_ghs.fire,
      fire_circle: data.sds_section2_ghs.fire_circle,
      gas: data.sds_section2_ghs.gas,
      corrosion: data.sds_section2_ghs.corrosion,
      toxic: data.sds_section2_ghs.toxic,
      exclamation: data.sds_section2_ghs.exclamation,
      health: data.sds_section2_ghs.health,
      environment: data.sds_section2_ghs.environment,
      explosives: data.data.section2['27'].text,
      flammable_gases: data.data.section2['28'].text,
      aerosols: data.data.section2['29'].text,
      oxidizing_gases: data.data.section2['30'].text,
      gases_under_pressure: data.data.section2['31'].text,
      flammable_liquids: data.data.section2['32'].text,
      flammable_solids: data.data.section2['33'].text,
      self_reactive: data.data.section2['34'].text,
      pyrophoric_liquids: data.data.section2['35'].text,
      pyrophoric_solids: data.data.section2['36'].text,
      self_heating: data.data.section2['37'].text,
      substances_and_mixtures: data.data.section2['38'].text,
      oxidizing_liquids: data.data.section2['39'].text,
      oxidizing_solids: data.data.section2['40'].text,
      organic_peroxides: data.data.section2['41'].text,
      corrosive_to_metals: data.data.section2['42'].text,
      desensitized_explosives: data.data.section2['43'].text,
      acute_toxicity_oral: data.data.section2['44'].text,
      acute_toxicity_dermal: data.data.section2['45'].text,
      acute_toxicity_inhalation_gases: data.data.section2['46'].text,
      acute_toxicity_inhalation_vapours: data.data.section2['47'].text,
      acute_toxicity_inhalation_dusts: data.data.section2['48'].text,
      acute_toxicity_inhalation_mists: data.data.section2['48'].text,
      skin_corrosion_irritation: data.data.section2['49'].text,
      serious_eye_damage_irritation: data.data.section2['50'].text,
      respiratory_sensitization: data.data.section2['51'].text,
      skin_sensitization: data.data.section2['52'].text,
      germ_cell_mutagenicity: data.data.section2['53'].text,
      carcinogenicity: data.data.section2['54'].text,
      aspiration_hazard: data.data.section2['58'].text,
      hazardous_to_the_aquatic_environment_acute: data.data.section2['59'].text,
      hazardous_to_the_aquatic_environment_long_term:
        data.data.section2['60'].text,
      hazardous_to_the_ozone_layer: data.data.section2['61'].text,
      un_number: data.sds_section14.un_number,
      reproductive_toxicities: data.data.section2['55'].map((x) => x.text),
      specific_target_organ_toxicity_single_exposures: data.data.section2[
        '56'
      ].map((x) => x.text),
      specific_target_organ_toxicity_repeated_exposures: data.data.section2[
        '57'
      ].map((x) => x.text),
      products: [],
    },
  });
  if (res) {
    await fetchCompanySdses();
    await fetchCompanySdsesCount();
  }
};

const downloadSelectedData = (): void => {
  const checkedFileList = companyFiles.value.filter(
    (row) => row.check === true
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
  await fetchCompanySdses();
  await fetchCompanySdsesCount();
});
</script>
