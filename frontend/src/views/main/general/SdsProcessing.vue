<template>
  <div>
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
          <div class="col sds-list-table mr-2">
            <CompanySdsTable
              class="mt-2"
              :itemsPerPage.sync="limit"
              :page.sync="page"
              :total="total"
              :safetyDataSheets="companyFiles"
              :allSdsCheck.sync="allSdsCheck"
              @showSdsDetail="showSdsDetail"
              @showPdf="showPdf"
              @fetchItems="fetchCompanySdses"
            />
          </div>
          <v-card
            class="mt-4 ml-2"
            v-bind:class="{
              'd-none': selectedPdfDisplayOption === 'none',
              'col-6': selectedPdfDisplayOption === 'default',
              'col-4': selectedPdfDisplayOption === 'min',
              'col-7': selectedPdfDisplayOption === 'max',
            }"
          >
            <PdfViewer
              class="sds-pdf-container"
              v-if="selectedPdfDisplayOption != 'none'"
              :pdf="pdfBlob"
              :fileName="sdsDetailItem.name"
              :pdpageScalefApp="pdpageScalefApp"
            />
          </v-card>
        </div>
      </div>

      <BottomSheet
        :selectedSds="sdsSelectedBottomSheetCheckedSum"
        :isDownloadable="false"
      />
    </v-main>

    <SdsTableDrawer
      v-if="showSdsDetailView"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :publishedAt="sdsDetailItem.published_at"
      :fileName="sdsDetailItem.name"
      :check="sdsDetailItem.check"
      :details="sdsDetailItem.data"
    />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, reactive, ref, watch } from 'vue';

import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions } from '@/lib/formItem';
import { store } from '@/store/index';
import {
  dispatchGetCompanySdsData,
  dispatchGetCompanySdses,
  dispatchGetCompanySdsesCount,
} from '@/store/main/actions';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanySdsTable, {
  CompanySds,
} from '@/views/components/views/dashboard/CompanySdsTable.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';

const allSdsCheck = ref<boolean>(false);
const showSdsDetailView = ref<boolean>(false);
const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref<string>('');
const companyFiles = ref<CompanySds[]>([]);
const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(100);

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
  sds_section2_label: {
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
  sds_section2_ghs: {
    id: 0,
    sds_id: '',
    explosives: '',
    flammableGases: '',
    aerosols: '',
    oxidizingGases: '',
    gasesUnderPressure: '',
    flammableLiquids: '',
    flammableSolids: '',
    selfReactive: '',
    pyrophoricLiquids: '',
    pyrophoricSolids: '',
    selfHeating: '',
    substancesAndMixtures: '',
    oxidizingLiquids: '',
    oxidizingSolids: '',
    organicPeroxides: '',
    corrosiveToMetals: '',
    desensitizedExplosives: '',
    acuteToxicityOral: '',
    acuteToxicityDermal: '',
    acuteToxicityInhalationGases: '',
    acuteToxicityInhalationVapours: '',
    acuteToxicityInhalationDusts: '',
    acuteToxicityInhalationMists: '',
    skinCorrosionIrritation: '',
    seriousEyeDamageIrritation: '',
    respiratorySensitization: '',
    skinSensitization: '',
    germCellMutagenicity: '',
    carcinogenicity: '',
    aspirationHazard: '',
    hazardousToTheAquaticEnvironmentAcute: '',
    hazardousToTheAquaticEnvironmentLongTerm: '',
    hazardousToTheOzoneLayer: '',
    created_at: '2022-10-03T06:40:48.580289',
    updated_at: '2022-10-03T06:40:48.580289',
    deleted_at: '',
  },
  sds_section2_ghs_reproductive_toxicities: [],
  sds_section2_ghs_toxicity_single_exposures: [],
  sds_section2_ghs_toxicity_repeated_exposures: [],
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
  sdsDetailItem.name = item.name;
  sdsDetailItem.company_name = item.company_name;
  sdsDetailItem.updated_by = item.updated_by;
  sdsDetailItem.timestamp = item.timestamp;
  sdsDetailItem.note = item.note;
  sdsDetailItem.status_id = item.status_id;
  sdsDetailItem.file_id = item.file_id;
  sdsDetailItem.company_id = item.company_id;
  sdsDetailItem.published_at = item.published_at;
  sdsDetailItem.revised_at = item.revised_at;
  sdsDetailItem.created_at = item.created_at;
  sdsDetailItem.updated_at = item.updated_at;
  sdsDetailItem.deleted_at = item.deleted_at;
};

const showSdsDetail = async (item): Promise<void> => {
  await fetchPdfData(item.uuid);

  bindSdsData(item);
  selectedPdfDisplayOption.value = 'none';
  showSdsDetailView.value = true;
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
    limit: limit.value,
    page: page.value,
    statusIdList: [
      StatusId.PROCESSING.value,
      StatusId.ANALIZED.value,
      StatusId.ASSISTANT_CHECKING.value,
      StatusId.ASSISTANT_DONE.value,
    ],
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
    total.value = res.data.total;
  }
};

onMounted(async (): Promise<void> => {
  await fetchCompanySdses();
  await fetchCompanySdsesCount();
});
</script>
