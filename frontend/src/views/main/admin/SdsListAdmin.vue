<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-start">
          <v-combobox
            v-model="keywordList"
            class="custom-form-item"
            label="ファイル名/製品名/化学物質名/CAS No.から検索できます"
            hint="Enterキーを押して、キーワードを確定してください。キーワードは複数入力することができます"
            prepend-inner-icon="mdi-magnify"
            single-line
            outlined
            multiple
            dense
            chips
            small-chips
            deletable-chips
            @change="resetPagenation(), fetchSdses()"
          />

          <v-btn
            class="ml-5 custom-form-item"
            outlined
            @click="resetPagenation(), fetchSdses()"
          >
            検索する
          </v-btn>
          <v-btn
            class="ml-5 custom-form-item"
            outlined
            @click="resetSearchForm(), resetPagenation(), fetchSdses()"
          >
            リセット
          </v-btn>
          <v-spacer></v-spacer>
          <div
            class="d-flex flex-row align-start text-start pdf-display-selector"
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
          <div
            class="sds-list-table mr-2"
            v-bind:class="{
              'col-12': selectedPdfDisplayOption === 'none',
              'col-6': selectedPdfDisplayOption === 'default',
              'col-8': selectedPdfDisplayOption === 'min',
              'col-5': selectedPdfDisplayOption === 'max',
            }"
          >
            <CompanySdsTable
              class="mt-2"
              :itemsPerPage.sync="limit"
              :page.sync="page"
              :total="total"
              :safetyDataSheets.sync="sdses"
              :allSdsCheck.sync="allSdsCheck"
              :isLoading="isLoadingSdses"
              @showSdsDetail="showSdsDetail"
              @showPdf="showPdf"
              @fetchItems="fetchSdses"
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
              :fileName="sds.name"
              :pdpageScalefApp="pdpageScalefApp"
            />
          </v-card>
        </div>
      </div>

      <BottomSheet
        :selectedSds="sdsSelectedBottomSheetCheckedSum"
        @delete="deleteSdses"
      />
    </v-main>
    <SdsTableDrawer
      v-if="showSdsDetailView"
      :isLoadingSds="isLoadingSds"
      :statusList="statusList"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :statusId.sync="sds.status_id"
      :publishedAt.sync="sds.published_at"
      :revisedAt.sync="sds.revised_at"
      :createdAt="sds.created_at"
      :updatedAt="sds.updated_at"
      :fileName.sync="sds.name"
      :check="sds.check"
      :companyName.sync="sds.company_name"
      :products.sync="sds.sds_products"
      :note.sync="sds.note"
      :bomb.sync="sds.sds_section2_label.bomb"
      :fire.sync="sds.sds_section2_label.fire"
      :fireCircle.sync="sds.sds_section2_label.fire_circle"
      :gas.sync="sds.sds_section2_label.gas"
      :toxic.sync="sds.sds_section2_label.toxic"
      :corrosion.sync="sds.sds_section2_label.corrosion"
      :exclamation.sync="sds.sds_section2_label.exclamation"
      :health.sync="sds.sds_section2_label.health"
      :environment.sync="sds.sds_section2_label.environment"
      :signalWords.sync="sds.sds_section2_label.signal_words"
      :explosives.sync="sds.sds_section2_ghs.explosives"
      :flammableGases.sync="sds.sds_section2_ghs.flammableGases"
      :aerosols.sync="sds.sds_section2_ghs.aerosols"
      :oxidizingGases.sync="sds.sds_section2_ghs.oxidizingGases"
      :gasesUnderPressure.sync="sds.sds_section2_ghs.gasesUnderPressure"
      :flammableLiquids.sync="sds.sds_section2_ghs.flammableLiquids"
      :flammableSolids.sync="sds.sds_section2_ghs.flammableSolids"
      :selfReactive.sync="sds.sds_section2_ghs.selfReactive"
      :pyrophoricLiquids.sync="sds.sds_section2_ghs.pyrophoricLiquids"
      :pyrophoricSolids.sync="sds.sds_section2_ghs.pyrophoricSolids"
      :selfHeating.sync="sds.sds_section2_ghs.selfHeating"
      :substancesAndMixtures.sync="sds.sds_section2_ghs.substancesAndMixtures"
      :oxidizingLiquids.sync="sds.sds_section2_ghs.oxidizingLiquids"
      :oxidizingSolids.sync="sds.sds_section2_ghs.oxidizingSolids"
      :organicPeroxides.sync="sds.sds_section2_ghs.organicPeroxides"
      :corrosiveToMetals.sync="sds.sds_section2_ghs.corrosiveToMetals"
      :desensitizedExplosives.sync="sds.sds_section2_ghs.desensitizedExplosives"
      :acuteToxicityOral.sync="sds.sds_section2_ghs.acuteToxicityOral"
      :acuteToxicityDermal.sync="sds.sds_section2_ghs.acuteToxicityDermal"
      :acuteToxicityInhalationGases.sync="
        sds.sds_section2_ghs.acuteToxicityInhalationGases
      "
      :acuteToxicityInhalationVapours.sync="
        sds.sds_section2_ghs.acuteToxicityInhalationVapours
      "
      :acuteToxicityInhalationDusts.sync="
        sds.sds_section2_ghs.acuteToxicityInhalationDusts
      "
      :acuteToxicityInhalationMists.sync="
        sds.sds_section2_ghs.acuteToxicityInhalationMists
      "
      :skinCorrosionIrritation.sync="
        sds.sds_section2_ghs.skinCorrosionIrritation
      "
      :seriousEyeDamageIrritation.sync="
        sds.sds_section2_ghs.seriousEyeDamageIrritation
      "
      :respiratorySensitization.sync="
        sds.sds_section2_ghs.respiratorySensitization
      "
      :skinSensitization.sync="sds.sds_section2_ghs.skinSensitization"
      :germCellMutagenicity.sync="sds.sds_section2_ghs.germCellMutagenicity"
      :carcinogenicity.sync="sds.sds_section2_ghs.carcinogenicity"
      :reproductiveToxicities.sync="
        sds.sds_section2_ghs_reproductive_toxicities
      "
      :specificTargetOrganToxicitySingleExposures.sync="
        sds.sds_section2_ghs_toxicity_single_exposures
      "
      :specificTargetOrganToxicityRepeatedExposures.sync="
        sds.sds_section2_ghs_toxicity_repeated_exposures
      "
      :aspirationHazard.sync="sds.sds_section2_ghs.aspirationHazard"
      :hazardousToTheAquaticEnvironmentAcute.sync="
        sds.sds_section2_ghs.hazardousToTheAquaticEnvironmentAcute
      "
      :hazardousToTheAquaticEnvironmentLongTerm.sync="
        sds.sds_section2_ghs.hazardousToTheAquaticEnvironmentLongTerm
      "
      :hazardousToTheOzoneLayer.sync="
        sds.sds_section2_ghs.hazardousToTheOzoneLayer
      "
      :sdsSection8List.sync="sds.sds_section8_list"
      :unNumber.sync="sds.sds_section14.un_number"
      :hasPrevSds="hasPrevSds"
      :hasNextSds="hasNextSds"
      :productFormItems.sync="productFormItems"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="updateSds(sds.uuid, sds)"
      @deleteCompanySds="deleteSds(sds.uuid)"
    />
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, reactive, ref, watch } from 'vue';

import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { store } from '@/store/index';
import {
  dispatchDeleteCompanySdses,
  dispatchGetCompanySdsData,
  dispatchUpdateCompanySds,
} from '@/store/main/actionsMain';
import {
  dispatchAdminGetCompanySds,
  dispatchGetAdminSdses,
  dispatchAdminUpdateSds,
} from '@/store/main/actionsAdmin';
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
const sdses = ref<CompanySds[]>([]);
const keywordList = ref<Array<string>>([]);
const productFormItems = ref<Array<{ text: string; value: number }>>([]);
const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const isLoadingSdses = ref<boolean>(false);
const isLoadingSds = ref<boolean>(false);
const statusIdList = ref<Array<number>>([...StatusId.values()]);
const isUpdating = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const showData = ref<boolean>(false);
const dialog = ref<boolean>(false);

watch(allSdsCheck, (next, prev) => {
  sdses.value.forEach((row) => (row.check = next));
});

const sdsSelectedBottomSheetCheckedSum = computed((): number => {
  return sdses.value.filter((row) => row.check === true).length;
});

const sds = reactive<CompanySds>({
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
    signal_words: '',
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
  sds_section8_list: [],
  sds_section14: {
    id: 0,
    sds_id: '',
    un_number: '',
    created_at: '2022-10-03T06:40:48.580289',
    updated_at: '2022-10-03T06:40:48.580289',
    deleted_at: null,
  },
});

const currentIndex = ref(0);
const hasPrevSds = computed((): boolean => {
  return currentIndex.value > 0;
});

const hasNextSds = computed((): boolean => {
  return currentIndex.value < sdses.value.length - 1;
});

const showPrevSds = async (): Promise<void> => {
  const index = currentIndex.value - 1;

  showSdsDetail(sdses.value[index], index);
};

const showNextSds = async (): Promise<void> => {
  const index = currentIndex.value + 1;

  showSdsDetail(sdses.value[index], index);
};

const resetPagenation = (): void => {
  page.value = 1;
};

const resetSearchForm = (): void => {
  keywordList.value.splice(0);
};

const showSdsDetail = async (
  item: CompanySds,
  index: number
): Promise<void> => {
  // 一旦ビューを出す
  showSdsDetailView.value = true;
  isLoadingSds.value = true;

  await fetchSds(item.uuid);
  await fetchPdfData(item.uuid);

  selectedPdfDisplayOption.value = 'none';
  currentIndex.value = index;

  productFormItems.value.splice(0);
  productFormItems.value.push(
    ...sds.sds_products.map((x, idx) => {
      return {
        text: x.name,
        value: idx,
      };
    })
  );

  isLoadingSds.value = false;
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

const fetchSds = async (sdsId: string): Promise<void> => {
  isLoading.value = true;

  const fileUuid = sdsId;
  const res = await dispatchAdminGetCompanySds(store, {
    fileUuid: fileUuid,
  });
  if (res) {
    sds.uuid = res.data.sds.uuid;
    sds.id = res.data.sds.id;
    sds.name = res.data.sds.name;
    sds.note = res.data.sds.note;
    sds.company_id = res.data.sds.company_id;
    sds.company_name = res.data.sds.company_name;
    sds.status_id = res.data.sds.status_id;
    sds.updated_by = res.data.sds.updated_by;
    sds.timestamp = res.data.sds.timestamp;
    sds.published_at = res.data.sds.published_at;
    sds.revised_at = res.data.sds.revised_at;
    sds.created_at = res.data.sds.created_at;
    sds.updated_at = res.data.sds.updated_at;
    sds.deleted_at = res.data.sds.deleted_at;

    sds.sds_section2_label = res.data.sds.sds_section2_label;

    sds.sds_section2_ghs.explosives = res.data.sds.sds_section2_ghs.explosives;
    sds.sds_section2_ghs.flammableGases =
      res.data.sds.sds_section2_ghs.flammable_gases;
    sds.sds_section2_ghs.aerosols = res.data.sds.sds_section2_ghs.aerosols;
    sds.sds_section2_ghs.oxidizingGases =
      res.data.sds.sds_section2_ghs.oxidizing_gases;
    sds.sds_section2_ghs.gasesUnderPressure =
      res.data.sds.sds_section2_ghs.gases_under_pressure;
    sds.sds_section2_ghs.flammableLiquids =
      res.data.sds.sds_section2_ghs.flammable_liquids;
    sds.sds_section2_ghs.flammableSolids =
      res.data.sds.sds_section2_ghs.flammable_solids;
    sds.sds_section2_ghs.selfReactive =
      res.data.sds.sds_section2_ghs.self_reactive;
    sds.sds_section2_ghs.pyrophoricLiquids =
      res.data.sds.sds_section2_ghs.pyrophoric_liquids;
    sds.sds_section2_ghs.pyrophoricSolids =
      res.data.sds.sds_section2_ghs.pyrophoric_solids;
    sds.sds_section2_ghs.selfHeating =
      res.data.sds.sds_section2_ghs.self_heating;
    sds.sds_section2_ghs.substancesAndMixtures =
      res.data.sds.sds_section2_ghs.substances_and_mixtures;
    sds.sds_section2_ghs.oxidizingLiquids =
      res.data.sds.sds_section2_ghs.oxidizing_liquids;
    sds.sds_section2_ghs.oxidizingSolids =
      res.data.sds.sds_section2_ghs.oxidizing_solids;
    sds.sds_section2_ghs.organicPeroxides =
      res.data.sds.sds_section2_ghs.organic_peroxides;
    sds.sds_section2_ghs.corrosiveToMetals =
      res.data.sds.sds_section2_ghs.corrosive_to_metals;
    sds.sds_section2_ghs.desensitizedExplosives =
      res.data.sds.sds_section2_ghs.desensitized_explosives;
    sds.sds_section2_ghs.acuteToxicityOral =
      res.data.sds.sds_section2_ghs.acute_toxicity_oral;
    sds.sds_section2_ghs.acuteToxicityDermal =
      res.data.sds.sds_section2_ghs.acute_toxicity_dermal;
    sds.sds_section2_ghs.acuteToxicityInhalationGases =
      res.data.sds.sds_section2_ghs.acute_toxicity_inhalation_gases;
    sds.sds_section2_ghs.acuteToxicityInhalationVapours =
      res.data.sds.sds_section2_ghs.acute_toxicity_inhalation_vapours;
    sds.sds_section2_ghs.acuteToxicityInhalationDusts =
      res.data.sds.sds_section2_ghs.acute_toxicity_inhalation_dusts;
    sds.sds_section2_ghs.acuteToxicityInhalationMists =
      res.data.sds.sds_section2_ghs.acute_toxicity_inhalation_mists;
    sds.sds_section2_ghs.skinCorrosionIrritation =
      res.data.sds.sds_section2_ghs.skin_corrosion_irritation;
    sds.sds_section2_ghs.seriousEyeDamageIrritation =
      res.data.sds.sds_section2_ghs.serious_eye_damage_irritation;
    sds.sds_section2_ghs.respiratorySensitization =
      res.data.sds.sds_section2_ghs.respiratory_sensitization;
    sds.sds_section2_ghs.skinSensitization =
      res.data.sds.sds_section2_ghs.skin_sensitization;
    sds.sds_section2_ghs.germCellMutagenicity =
      res.data.sds.sds_section2_ghs.germ_cell_mutagenicity;
    sds.sds_section2_ghs.carcinogenicity =
      res.data.sds.sds_section2_ghs.carcinogenicity;
    sds.sds_section2_ghs.aspirationHazard =
      res.data.sds.sds_section2_ghs.aspiration_hazard;
    sds.sds_section2_ghs.hazardousToTheAquaticEnvironmentAcute =
      res.data.sds.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute;
    sds.sds_section2_ghs.hazardousToTheAquaticEnvironmentLongTerm =
      res.data.sds.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term;
    sds.sds_section2_ghs.hazardousToTheOzoneLayer =
      res.data.sds.sds_section2_ghs.hazardous_to_the_ozone_layer;
    sds.sds_section2_ghs_reproductive_toxicities =
      res.data.sds.sds_section2_ghs_reproductive_toxicities;
    sds.sds_section2_ghs_toxicity_single_exposures =
      res.data.sds.sds_section2_ghs_toxicity_single_exposures;
    sds.sds_section2_ghs_toxicity_repeated_exposures =
      res.data.sds.sds_section2_ghs_toxicity_repeated_exposures;

    sds.sds_section8_list = res.data.sds.sds_section8_list;
    sds.sds_section14 = res.data.sds.sds_section14;
    sds.sds_products = res.data.sds.sds_products;

    productFormItems.value.splice(0);
    productFormItems.value.push(
      ...res.data.sds.sds_products.map((x, idx) => {
        return {
          text: x.name,
          value: idx,
        };
      })
    );
  }

  isLoading.value = false;
};

const fetchSdses = async (): Promise<void> => {
  isLoadingSdses.value = true;

  sdses.value.splice(0);

  const statusIdList = [...StatusId.values()];
  const res = await dispatchGetAdminSdses(store, {
    page: page.value - 1,
    limit: limit.value,
    showDeletedSds: true,
    keywordList: keywordList.value,
    statusIdList: statusIdList,
  });
  if (res) {
    sdses.value.push(
      ...res.data.sdses.map((x) => {
        return { ...x, check: false };
      })
    );
    total.value = res.data.total;
  }

  isLoadingSdses.value = false;
};

const deleteSds = async (fileUuid: string): Promise<void> => {
  const res = await dispatchDeleteCompanySdses(store, {
    companyId: store.state.main.company.uuid,
    form: {
      sds_uuid_list: [fileUuid],
    },
  });
  if (res) {
    await fetchSdses();
  }
};

const deleteSdses = async (): Promise<void> => {
  const checkedFileList = sdses.value.filter((row) => row.check === true);

  const res = await dispatchDeleteCompanySdses(store, {
    companyId: store.state.main.company.uuid,
    form: {
      sds_uuid_list: checkedFileList.map((x) => x.uuid),
    },
  });
  if (res) {
    await fetchSdses();
  }
};

const updateSds = async (sdsId: string, data: CompanySds): Promise<void> => {
  const res = await dispatchAdminUpdateSds(store, {
    sdsId: sdsId,
    form: {
      name: data.name,
      note: data.note,
      status_id: data.status_id,
      company_name: data.company_name,
      published_at: data.published_at,
      revised_at: data.revised_at,
      bomb: data.sds_section2_label.bomb,
      fire: data.sds_section2_label.fire,
      fire_circle: data.sds_section2_label.fire_circle,
      gas: data.sds_section2_label.gas,
      corrosion: data.sds_section2_label.corrosion,
      toxic: data.sds_section2_label.toxic,
      exclamation: data.sds_section2_label.exclamation,
      health: data.sds_section2_label.health,
      environment: data.sds_section2_label.environment,
      signal_words: data.sds_section2_label.signal_words,
      explosives: data.sds_section2_ghs.explosives,
      flammable_gases: data.sds_section2_ghs.flammableGases,
      aerosols: data.sds_section2_ghs.aerosols,
      oxidizing_gases: data.sds_section2_ghs.oxidizingGases,
      gases_under_pressure: data.sds_section2_ghs.gasesUnderPressure,
      flammable_liquids: data.sds_section2_ghs.flammableLiquids,
      flammable_solids: data.sds_section2_ghs.flammableSolids,
      self_reactive: data.sds_section2_ghs.selfReactive,
      pyrophoric_liquids: data.sds_section2_ghs.pyrophoricLiquids,
      pyrophoric_solids: data.sds_section2_ghs.pyrophoricSolids,
      self_heating: data.sds_section2_ghs.selfHeating,
      substances_and_mixtures: data.sds_section2_ghs.substancesAndMixtures,
      oxidizing_liquids: data.sds_section2_ghs.oxidizingLiquids,
      oxidizing_solids: data.sds_section2_ghs.oxidizingSolids,
      organic_peroxides: data.sds_section2_ghs.organicPeroxides,
      corrosive_to_metals: data.sds_section2_ghs.corrosiveToMetals,
      desensitized_explosives: data.sds_section2_ghs.desensitizedExplosives,
      acute_toxicity_oral: data.sds_section2_ghs.acuteToxicityOral,
      acute_toxicity_dermal: data.sds_section2_ghs.acuteToxicityDermal,
      acute_toxicity_inhalation_gases:
        data.sds_section2_ghs.acuteToxicityInhalationGases,
      acute_toxicity_inhalation_vapours:
        data.sds_section2_ghs.acuteToxicityInhalationVapours,
      acute_toxicity_inhalation_dusts:
        data.sds_section2_ghs.acuteToxicityInhalationDusts,
      acute_toxicity_inhalation_mists:
        data.sds_section2_ghs.acuteToxicityInhalationMists,
      skin_corrosion_irritation: data.sds_section2_ghs.skinCorrosionIrritation,
      serious_eye_damage_irritation:
        data.sds_section2_ghs.seriousEyeDamageIrritation,
      respiratory_sensitization: data.sds_section2_ghs.respiratorySensitization,
      skin_sensitization: data.sds_section2_ghs.skinSensitization,
      germ_cell_mutagenicity: data.sds_section2_ghs.germCellMutagenicity,
      carcinogenicity: data.sds_section2_ghs.carcinogenicity,
      aspiration_hazard: data.sds_section2_ghs.aspirationHazard,
      hazardous_to_the_aquatic_environment_acute:
        data.sds_section2_ghs.hazardousToTheAquaticEnvironmentAcute,
      hazardous_to_the_aquatic_environment_long_term:
        data.sds_section2_ghs.hazardousToTheAquaticEnvironmentLongTerm,
      hazardous_to_the_ozone_layer:
        data.sds_section2_ghs.hazardousToTheOzoneLayer,
      un_number: data.sds_section14.un_number,
      reproductive_toxicities:
        data.sds_section2_ghs_reproductive_toxicities.map((x) => x.text),
      specific_target_organ_toxicity_single_exposures:
        data.sds_section2_ghs_toxicity_single_exposures.map((x) => x.text),
      specific_target_organ_toxicity_repeated_exposures:
        data.sds_section2_ghs_toxicity_repeated_exposures.map((x) => x.text),
      sds_section8_list: sds.sds_section8_list.map((x) => {
        return x.skin_protection;
      }),
      products: data.sds_products.map((x) => {
        return {
          name: x.name,
          sds_section3_list: x.sds_section3_list.map((s3) => {
            return {
              material_name: s3.material_name,
              concentration: s3.concentration,
              encs_number: s3.encs_number,
              ishl_number: s3.ishl_number,
              sds_section3_cas_list: s3.sds_section3_cas_list.map((cas) => {
                return {
                  cas_number: cas.cas_number,
                };
              }),
            };
          }),
          sds_section8_acgih_list: x.sds_section8_acgih_list.map((section8) => {
            return {
              category: section8.category,
              ppm: section8.ppm,
              amount: section8.amount,
              other: section8.other,
              material_list: section8.material_list.map((material) => {
                return {
                  material_name: material.material_name,
                  cas_list: material.cas_list.map((cas) => {
                    return {
                      cas_number: cas.cas_number,
                    };
                  }),
                };
              }),
            };
          }),
          sds_section8_jsoh_list: x.sds_section8_jsoh_list.map((section8) => {
            return {
              category_concentration: section8.category_concentration,
              category_dust: section8.category_dust,
              category_dust_respirable: section8.category_dust_respirable,
              ppm: section8.ppm,
              amount: section8.amount,
              other: section8.other,
              material_list: section8.material_list.map((material) => {
                return {
                  material_name: material.material_name,
                  cas_list: material.cas_list.map((cas) => {
                    return {
                      cas_number: cas.cas_number,
                    };
                  }),
                };
              }),
            };
          }),
          sds_section8_dnel_dmel_list: x.sds_section8_dnel_dmel_list.map(
            (section8) => {
              return {
                category_user: section8.category_user,
                category_term: section8.category_term,
                category_dust_route: section8.category_dust_route,
                category_measurement: section8.category_measurement,
                ppm: section8.ppm,
                amount: section8.amount,
                other: section8.other,
                material_list: section8.material_list.map((material) => {
                  return {
                    material_name: material.material_name,
                    cas_list: material.cas_list.map((cas) => {
                      return {
                        cas_number: cas.cas_number,
                      };
                    }),
                  };
                }),
              };
            }
          ),
          sds_section9_list: x.sds_section9_list.map((s9) => {
            return {
              condition: s9.condition,
              flash_point: s9.flash_point,
              physical_condition: s9.physical_condition,
              form: s9.form,
              measurement_method: s9.measurement_method,
            };
          }),
          importers: x.sds_section1_importers.map((im) => {
            return {
              name: im.name,
              phone: im.phone,
              address: im.address,
            };
          }),
          manufacturers: x.sds_section1_manufacturers.map((im) => {
            return {
              name: im.name,
              phone: im.phone,
              address: im.address,
            };
          }),
        };
      }),
    },
  });
  if (res) {
    await fetchSdses();
  }
};

onMounted(async (): Promise<void> => {
  await fetchSdses();
});
</script>
