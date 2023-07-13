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
            :disabled="isLoadingSdses"
            @change="
              resetPagenation(),
                fetchCompanySdses(),
                fetchCompanySdsesCountWithCondition()
            "
          />

          <v-btn
            class="ml-5 custom-form-item"
            outlined
            :disabled="isLoadingSdses"
            @click="
              resetPagenation(),
                fetchCompanySdses(),
                fetchCompanySdsesCountWithCondition()
            "
          >
            検索する
          </v-btn>
          <v-btn
            class="ml-5 custom-form-item"
            outlined
            :disabled="isLoadingSdses"
            @click="
              resetSearchForm(),
                resetPagenation(),
                fetchCompanySdses(),
                fetchCompanySdsesCountWithCondition()
            "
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
            class="col sds-list-table mr-2"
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
              :safetyDataSheets.sync="companyFiles"
              :allSdsCheck.sync="allSdsCheck"
              @showSdsDetail="showSdsDetail"
              @showPdf="showPdf"
              @fetchItems="
                fetchCompanySdses(), fetchCompanySdsesCountWithCondition()
              "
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
              :fileName="pdfName"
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
      :isEditing.sync="isEditing"
      :isLoadingSds="isLoadingSds"
      :statusList="statusList"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :statusId.sync="sdsDetailItem.status_id"
      :publishedAt.sync="sdsDetailItem.published_at"
      :revisedAt.sync="sdsDetailItem.revised_at"
      :updatedAt="sdsDetailItem.updated_at"
      :fileName.sync="sdsDetailItem.name"
      :check="sdsDetailItem.check"
      :products.sync="sdsDetailItem.sds_products"
      :note.sync="sdsDetailItem.note"
      :explosives.sync="sdsDetailItem.sds_section2_ghs.explosives"
      :flammableGases.sync="sdsDetailItem.sds_section2_ghs.flammableGases"
      :aerosols.sync="sdsDetailItem.sds_section2_ghs.aerosols"
      :oxidizingGases.sync="sdsDetailItem.sds_section2_ghs.oxidizingGases"
      :gasesUnderPressure.sync="
        sdsDetailItem.sds_section2_ghs.gasesUnderPressure
      "
      :flammableLiquids.sync="sdsDetailItem.sds_section2_ghs.flammableLiquids"
      :flammableSolids.sync="sdsDetailItem.sds_section2_ghs.flammableSolids"
      :selfReactive.sync="sdsDetailItem.sds_section2_ghs.selfReactive"
      :pyrophoricLiquids.sync="sdsDetailItem.sds_section2_ghs.pyrophoricLiquids"
      :pyrophoricSolids.sync="sdsDetailItem.sds_section2_ghs.pyrophoricSolids"
      :selfHeating.sync="sdsDetailItem.sds_section2_ghs.selfHeating"
      :substancesAndMixtures.sync="
        sdsDetailItem.sds_section2_ghs.substancesAndMixtures
      "
      :oxidizingLiquids.sync="sdsDetailItem.sds_section2_ghs.oxidizingLiquids"
      :oxidizingSolids.sync="sdsDetailItem.sds_section2_ghs.oxidizingSolids"
      :organicPeroxides.sync="sdsDetailItem.sds_section2_ghs.organicPeroxides"
      :corrosiveToMetals.sync="sdsDetailItem.sds_section2_ghs.corrosiveToMetals"
      :desensitizedExplosives.sync="
        sdsDetailItem.sds_section2_ghs.desensitizedExplosives
      "
      :acuteToxicityOral.sync="sdsDetailItem.sds_section2_ghs.acuteToxicityOral"
      :acuteToxicityDermal.sync="
        sdsDetailItem.sds_section2_ghs.acuteToxicityDermal
      "
      :acuteToxicityInhalationGases.sync="
        sdsDetailItem.sds_section2_ghs.acuteToxicityInhalationGases
      "
      :acuteToxicityInhalationVapours.sync="
        sdsDetailItem.sds_section2_ghs.acuteToxicityInhalationVapours
      "
      :acuteToxicityInhalationDusts.sync="
        sdsDetailItem.sds_section2_ghs.acuteToxicityInhalationDusts
      "
      :acuteToxicityInhalationMists.sync="
        sdsDetailItem.sds_section2_ghs.acuteToxicityInhalationMists
      "
      :skinCorrosionIrritation.sync="
        sdsDetailItem.sds_section2_ghs.skinCorrosionIrritation
      "
      :seriousEyeDamageIrritation.sync="
        sdsDetailItem.sds_section2_ghs.seriousEyeDamageIrritation
      "
      :respiratorySensitization.sync="
        sdsDetailItem.sds_section2_ghs.respiratorySensitization
      "
      :skinSensitization.sync="sdsDetailItem.sds_section2_ghs.skinSensitization"
      :germCellMutagenicity.sync="
        sdsDetailItem.sds_section2_ghs.germCellMutagenicity
      "
      :carcinogenicity.sync="sdsDetailItem.sds_section2_ghs.carcinogenicity"
      :reproductiveToxicities.sync="
        sdsDetailItem.sds_section2_ghs_reproductive_toxicities
      "
      :specificTargetOrganToxicitySingleExposures.sync="
        sdsDetailItem.sds_section2_ghs_toxicity_single_exposures
      "
      :specificTargetOrganToxicityRepeatedExposures.sync="
        sdsDetailItem.sds_section2_ghs_toxicity_repeated_exposures
      "
      :aspirationHazard.sync="sdsDetailItem.sds_section2_ghs.aspirationHazard"
      :hazardousToTheAquaticEnvironmentAcute.sync="
        sdsDetailItem.sds_section2_ghs.hazardousToTheAquaticEnvironmentAcute
      "
      :hazardousToTheAquaticEnvironmentLongTerm.sync="
        sdsDetailItem.sds_section2_ghs.hazardousToTheAquaticEnvironmentLongTerm
      "
      :hazardousToTheOzoneLayer.sync="
        sdsDetailItem.sds_section2_ghs.hazardousToTheOzoneLayer
      "
      :unNumber.sync="sdsDetailItem.sds_section14.un_number"
      :hasPrevSds="hasPrevSds"
      :hasNextSds="hasNextSds"
      :productFormItems.sync="productFormItems"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="updateCompanySds(sdsDetailItem.uuid, sdsDetailItem)"
      @deleteCompanySds="deleteCompanySds(sdsDetailItem.uuid)"
      @cancelEdit="fetchCompanySds(sdsDetailItem.uuid)"
    />
  </div>
</template>

<script lang="ts">
import { computed, defineComponent, onMounted, reactive, ref, watch } from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';

import { Sds } from '@/interfaces/model/general/sds';
import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { store } from '@/store/index';
import {
  dispatchDeleteCompanySdses,
  dispatchGetCompanySds,
  dispatchGetCompanySdsPdf,
  dispatchGetCompanySdses,
  dispatchGetCompanySdsesCount,
  dispatchUpdateCompanySds,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanySdsTable from '@/views/components/views/dashboard/CompanySdsTableCannotAnalysis.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';

export default defineComponent({
  components: {
    BottomSheet,
    CompanySdsTable,
    SdsTableDrawer,
    PdfViewer
  },
  beforeRouteLeave(to: Route, from: Route, next: NavigationGuardNext): void {
    if (this.isEditing) {
      const isAllowed: boolean = window.confirm('編集中の作業は保存されませんが、よろしいですか？');
      if (isAllowed) {
        next();
      }
    } else {
      next();
    }
  },
  setup(props) {
    const allSdsCheck = ref<boolean>(false);
    const showSdsDetailView = ref<boolean>(false);
    const selectedPdfDisplayOption = ref<string>('none');
    const pdfBlob = ref<string>('');
    const pdfName = ref<string>('');
    const companyFiles = ref<Sds[]>([]);
    const keywordList = ref<Array<string>>([]);
    const total = ref<number>(0);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const currentIndex = ref(0);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const isEditing = ref<boolean>(false);

    watch(allSdsCheck, (next, prev) => {
      companyFiles.value.forEach((row) => (row.check = next));
    });

    const sdsSelectedBottomSheetCheckedSum = computed((): number => {
      return companyFiles.value.filter((row) => row.check === true).length;
    });

    const sdsDetailItem = reactive<Sds>({
      id: 1091,
      uuid: 'ad6d466f-66e0-4b2b-bc0a-cd714924a44c',
      name: 'document.pdf',
      status_id: 20000,
      timestamp: 1671151105,
      note: '',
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
      sds_section8_list: [],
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
      sdsDetailItem.name = item.name;
      sdsDetailItem.uuid = item.uuid;
      sdsDetailItem.updated_by = item.updated_by;
      sdsDetailItem.timestamp = item.timestamp;
      sdsDetailItem.note = item.note;
      sdsDetailItem.status_id = item.status_id;
      sdsDetailItem.company_id = item.company_id;
      sdsDetailItem.published_at = item.published_at;
      sdsDetailItem.revised_at = item.revised_at;

      sdsDetailItem.sds_section2_ghs.explosives = item.sds_section2_ghs.explosives;
      sdsDetailItem.sds_section2_ghs.flammableGases =
        item.sds_section2_ghs.flammable_gases;
      sdsDetailItem.sds_section2_ghs.aerosols = item.sds_section2_ghs.aerosols;
      sdsDetailItem.sds_section2_ghs.oxidizingGases =
        item.sds_section2_ghs.oxidizing_gases;
      sdsDetailItem.sds_section2_ghs.gasesUnderPressure =
        item.sds_section2_ghs.gases_under_pressure;
      sdsDetailItem.sds_section2_ghs.flammableLiquids =
        item.sds_section2_ghs.flammable_liquids;
      sdsDetailItem.sds_section2_ghs.flammableSolids =
        item.sds_section2_ghs.flammable_solids;
      sdsDetailItem.sds_section2_ghs.selfReactive =
        item.sds_section2_ghs.self_reactive;
      sdsDetailItem.sds_section2_ghs.pyrophoricLiquids =
        item.sds_section2_ghs.pyrophoric_liquids;
      sdsDetailItem.sds_section2_ghs.pyrophoricSolids =
        item.sds_section2_ghs.pyrophoric_solids;
      sdsDetailItem.sds_section2_ghs.selfHeating =
        item.sds_section2_ghs.self_heating;
      sdsDetailItem.sds_section2_ghs.substancesAndMixtures =
        item.sds_section2_ghs.substances_and_mixtures;
      sdsDetailItem.sds_section2_ghs.oxidizingLiquids =
        item.sds_section2_ghs.oxidizing_liquids;
      sdsDetailItem.sds_section2_ghs.oxidizingSolids =
        item.sds_section2_ghs.oxidizing_solids;
      sdsDetailItem.sds_section2_ghs.organicPeroxides =
        item.sds_section2_ghs.organic_peroxides;
      sdsDetailItem.sds_section2_ghs.corrosiveToMetals =
        item.sds_section2_ghs.corrosive_to_metals;
      sdsDetailItem.sds_section2_ghs.desensitizedExplosives =
        item.sds_section2_ghs.desensitized_explosives;
      sdsDetailItem.sds_section2_ghs.acuteToxicityOral =
        item.sds_section2_ghs.acute_toxicity_oral;
      sdsDetailItem.sds_section2_ghs.acuteToxicityDermal =
        item.sds_section2_ghs.acute_toxicity_dermal;
      sdsDetailItem.sds_section2_ghs.acuteToxicityInhalationGases =
        item.sds_section2_ghs.acute_toxicity_inhalation_gases;
      sdsDetailItem.sds_section2_ghs.acuteToxicityInhalationVapours =
        item.sds_section2_ghs.acute_toxicity_inhalation_vapours;
      sdsDetailItem.sds_section2_ghs.acuteToxicityInhalationDusts =
        item.sds_section2_ghs.acute_toxicity_inhalation_dusts;
      sdsDetailItem.sds_section2_ghs.acuteToxicityInhalationMists =
        item.sds_section2_ghs.acute_toxicity_inhalation_mists;
      sdsDetailItem.sds_section2_ghs.skinCorrosionIrritation =
        item.sds_section2_ghs.skin_corrosion_irritation;
      sdsDetailItem.sds_section2_ghs.seriousEyeDamageIrritation =
        item.sds_section2_ghs.serious_eye_damage_irritation;
      sdsDetailItem.sds_section2_ghs.respiratorySensitization =
        item.sds_section2_ghs.respiratory_sensitization;
      sdsDetailItem.sds_section2_ghs.skinSensitization =
        item.sds_section2_ghs.skin_sensitization;
      sdsDetailItem.sds_section2_ghs.germCellMutagenicity =
        item.sds_section2_ghs.germ_cell_mutagenicity;
      sdsDetailItem.sds_section2_ghs.carcinogenicity =
        item.sds_section2_ghs.carcinogenicity;
      sdsDetailItem.sds_section2_ghs.aspirationHazard =
        item.sds_section2_ghs.aspiration_hazard;
      sdsDetailItem.sds_section2_ghs.hazardousToTheAquaticEnvironmentAcute =
        item.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute;
      sdsDetailItem.sds_section2_ghs.hazardousToTheAquaticEnvironmentLongTerm =
        item.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term;
      sdsDetailItem.sds_section2_ghs.hazardousToTheOzoneLayer =
        item.sds_section2_ghs.hazardous_to_the_ozone_layer;
      sdsDetailItem.sds_section2_ghs_reproductive_toxicities =
        item.sds_section2_ghs_reproductive_toxicities;
      sdsDetailItem.sds_section2_ghs_toxicity_single_exposures =
        item.sds_section2_ghs_toxicity_single_exposures;
      sdsDetailItem.sds_section2_ghs_toxicity_repeated_exposures =
        item.sds_section2_ghs_toxicity_repeated_exposures;

      sdsDetailItem.sds_section14 = item.sds_section14;

      sdsDetailItem.created_at = item.created_at;
      sdsDetailItem.updated_at = item.updated_at;
      sdsDetailItem.deleted_at = item.deleted_at;

      sdsDetailItem.sds_products = item.sds_products;
    };

    const resetPagenation = (): void => {
      page.value = 1;
    };

    const resetSearchForm = (): void => {
      keywordList.value.splice(0);
    };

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
      // 一旦ビューを出す
      showSdsDetailView.value = true;
      isLoadingSds.value = true;

      await fetchCompanySds(item.uuid);
      await fetchPdfData(item.uuid);

      selectedPdfDisplayOption.value = 'none';
      currentIndex.value = index;

      productFormItems.value.splice(0);
      productFormItems.value.push(
        ...sdsDetailItem.sds_products.map((x, idx) => {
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
      pdfName.value = item.name;
    };

    const pdpageScalefApp = computed((): string => {
      return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
    });

    const fetchPdfData = async (fileUuid: string): Promise<void> => {
      const res = await dispatchGetCompanySdsPdf(store, {
        companyId: store.state.main.company.uuid,
        fileUuid: fileUuid,
      });
      if (res) {
        pdfBlob.value = `data:application/pdf;base64,${res.data.data}`;
      }
    };

    const fetchCompanySds = async (sdsId: string): Promise<void> => {
      const res = await dispatchGetCompanySds(store, {
        sdsId: sdsId,
        companyId: store.state.main.company.uuid,
      });

      if (res) {
        bindSdsData(res.data.sds);
      }
    };

    const fetchCompanySdses = async (): Promise<void> => {
      companyFiles.value.splice(0);

      const res = await dispatchGetCompanySdses(store, {
        companyId: store.state.main.company.uuid,
        limit: limit.value,
        page: page.value - 1,
        keywordList: keywordList.value,
        statusIdList: [StatusId.ERROR.value],
      });
      if (res) {
        companyFiles.value.splice(0);
        companyFiles.value.push(
          ...res.data.sdses.map((x) => {
            return { ...x, check: false };
          })
        );
      }
    };

    const fetchCompanySdsesCountWithCondition = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await dispatchGetCompanySdsesCount(store, {
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        statusIdList: [StatusId.ERROR.value],
      });
      if (res) {
        total.value = res.data.total;
      }

      isLoadingSdses.value = false;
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

    const updateCompanySds = async (fileId: string, data: Sds): Promise<void> => {
      const res = await dispatchUpdateCompanySds(store, {
        companyId: store.state.main.company.uuid,
        fileId: fileId,
        form: {
          name: data.name,
          note: data.note,
          status_id: data.status_id,
          published_at: data.published_at,
          revised_at: data.revised_at,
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
          products: data.sds_products.map((x) => {
            return {
              name: x.name,
              sds_section2_label: {
                bomb: x.sds_section2_label.bomb,
                fire: x.sds_section2_label.fire,
                fire_circle: x.sds_section2_label.fire_circle,
                gas: x.sds_section2_label.gas,
                corrosion: x.sds_section2_label.corrosion,
                toxic: x.sds_section2_label.toxic,
                exclamation: x.sds_section2_label.exclamation,
                health: x.sds_section2_label.health,
                environment: x.sds_section2_label.environment,
                signal_words: x.sds_section2_label.signal_words,
              },
              sds_section3_list: x.sds_section3_list.map((s3) => {
                return {
                  material_name: s3.material_name,
                  concentration: s3.concentration,
                  concentration_inequarity_sign_min: s3.concentration_inequarity_sign_min,
                  concentration_inequarity_sign_max: s3.concentration_inequarity_sign_max,
                  concentration_unit: s3.concentration_unit,
                  concentration_min: s3.concentration_min,
                  concentration_max: s3.concentration_max,
                  encs_number: s3.encs_number,
                  ishl_number: s3.ishl_number,
                  sds_section3_cas_list: s3.sds_section3_cas_list.map((cas) => {
                    return {
                      cas_number: cas.cas_number,
                    };
                  }),
                };
              }),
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
                  email: im.email,
                };
              }),
              manufacturers: x.sds_section1_manufacturers.map((im) => {
                return {
                  name: im.name,
                  phone: im.phone,
                  address: im.address,
                  email: im.email,
                };
              }),
            };
          }),
        },
      });
      if (res) {
        await fetchCompanySdses();
        await fetchCompanySdsesCount();
        await fetchCompanySdsesCountWithCondition();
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
        await fetchCompanySdsesCountWithCondition();
      }
    };

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = "編集中の作業は保存されませんが、よろしいですか？";
      }
    };

    onMounted(async (): Promise<void> => {
      window.onbeforeunload = confirmSave;

      await fetchCompanySdses();
      await fetchCompanySdsesCount();
      await fetchCompanySdsesCountWithCondition();
    });

    return {
      keywordList,
      pdfBlob,
      pdfName,
      limit,
      total,
      page,
      statusList,
      sdsSelectedBottomSheetCheckedSum,
      allSdsCheck,
      pdfDisplayOptions,
      sdsDetailItem,
      companyFiles,
      isLoadingSdses,
      isLoadingSds,
      isEditing,
      showSdsDetailView,
      pdpageScalefApp,
      productFormItems,
      selectedPdfDisplayOption,
      showPrevSds,
      showNextSds,
      hasPrevSds,
      hasNextSds,
      showPdf,
      showSdsDetail,
      deleteCompanySds,
      updateCompanySds,
      resetPagenation,
      resetSearchForm,
      fetchCompanySdses,
      fetchCompanySdsesCount,
      fetchCompanySdsesCountWithCondition,
      fetchCompanySds,
      fetchPdfData,
    };
  }
});
</script>
