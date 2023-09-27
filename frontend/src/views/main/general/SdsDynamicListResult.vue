<template>
  <div>
    <v-main class="d-flex flex-row fill-height pt-0">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row align-start mb-3">
          <router-link :to="{ name: 'sdsDynamicList' }"
            ><div class="font-bold primary--text">
              < 一覧に戻る
            </div></router-link
          >
          <v-spacer></v-spacer>
        </div>
        <div class="align-start mt-5">
          <h2 class="font-bold" style="font-size: 20px">
            {{ dynamicList.name }}
          </h2>
          <div class="d-flex flex-row align-start mt-2">
            <div class="mr-2">
              最終更新日：{{ formatToDate(dynamicList.updated_at) }}
            </div>
            <div class="ml-2">作成者：ケミカン運営</div>
          </div>
        </div>
        <div
          class="mt-8 description-text"
          style="
            background-color: white;
            border-radius: 3px;
            color: #6c6c6c;
            padding: 15px;
          "
        >
          {{ dynamicList.description }}
        </div>
        <div class="text-left mt-5 text-subtitle-2">
          <v-icon color="info">mdi-information</v-icon>
          リストチェック完了：{{ lastCount }}/{{
            uploadedTotal
          }}、次回更新日時：{{ nextUpdateDate() }}
        </div>
        <div class="d-flex flex-row mt-8">
          <div class="mr-2 text-center">
            対象SDS
            <div class="font-bold" style="color: #0f8277; font-size: 30px">
              {{ dynamicList.total }}
            </div>
          </div>
          <v-spacer></v-spacer>
          <div class="d-flex flex-row align-end fill-height">
            <v-btn
              @click="exportDynamicListResults"
              class="ml-5 custom-form-item"
              outlined
            >
              一括エクスポート
            </v-btn>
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
            <DynamicListResultTable
              class="mt-2"
              :itemsPerPage.sync="limit"
              :page.sync="page"
              :total="total"
              :safetyDataSheets.sync="companyFiles"
              :isLoading="isLoadingSdses"
              @showSdsDetail="showSdsDetail"
              @showPdf="showPdf"
              @fetchItems="
                fetchDynamicListResults(), fetchDynamicListResultsCount()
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
    </v-main>
    <SdsTableDrawer
      v-if="showSdsDetailView"
      :isEditing.sync="isEditing"
      :isLoadingSds="isLoadingSds"
      :statusList="statusList"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :uuid="sds.uuid"
      :statusId.sync="sds.status_id"
      :publishedAt.sync="sds.published_at"
      :revisedAt.sync="sds.revised_at"
      :createdAt="sds.created_at"
      :updatedAt="sds.updated_at"
      :fileName.sync="sds.name"
      :check="sds.check"
      :products.sync="sds.sds_products"
      :note.sync="sds.note"
      :sdsSection8List.sync="sds.sds_section8_list"
      :unNumber.sync="sds.sds_section14.un_number"
      :hasPrevSds="hasPrevSds"
      :hasNextSds="hasNextSds"
      :productFormItems.sync="productFormItems"
      :materialFormItems.sync="materialFormItems"
      :casFormItems.sync="casFormItems"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="doUpdateCompanySds(sds.uuid, sds)"
      @deleteCompanySds="doDeleteCompanySds(sds.uuid)"
      @cancelEdit="cancelEdit(sds.uuid)"
    />
  </div>
</template>

<script lang="ts">
import {
  computed,
  defineComponent,
  onMounted,
  reactive,
  ref,
  watch,
} from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';

import { FormItem } from '@/interfaces/lib/model';
import { Sds } from '@/interfaces/model/general/sds';
import { NewSds } from '@/lib/constructor/model/general/sds';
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
  dispatchGetDynamicList,
  dispatchGetDynamicListResults,
  dispatchGetExportDynamicListResults,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';
import {
  useSdsComposable,
  SdsTable,
} from '@/views/composables/main/general/useSds.ts';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import CompanySdsTable from '@/views/components/views/dashboard/CompanySdsTable.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import DynamicListResultTable from '@/views/components/views/dashboard/DynamicListResultTable.vue';
import SdsSearchForm from '@/views/components/views/dashboard/SdsSearchForm.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';
import router from '@/router';
import { formatToDate } from '@/lib/formatter';

export default defineComponent({
  components: {
    BottomSheet,
    CompanySdsTable,
    SdsTableDrawer,
    SdsSearchForm,
    PdfViewer,
    dispatchGetDynamicList,
    dispatchGetCompanySdsesCount,
    DynamicListResultTable,
    formatToDate,
  },
  beforeRouteLeave(to: Route, from: Route, next: NavigationGuardNext): void {
    if (this.isEditing) {
      const isAllowed: boolean = window.confirm(
        '編集中の作業は保存されませんが、よろしいですか？'
      );
      if (isAllowed) {
        next();
      }
    } else {
      next();
    }
  },
  setup(props) {
    const nextUpdateDate = () => {
      const japanNow = new Date(
        new Date().toLocaleString('en-US', { timeZone: 'Asia/Tokyo' })
      );

      japanNow.setDate(japanNow.getDate() + 1);
      japanNow.setHours(0, 30, 0, 0);

      const nextUpdateTime = new Date(
        japanNow.toLocaleString('en-US', {
          timeZone: Intl.DateTimeFormat().resolvedOptions().timeZone,
        })
      );

      const year = nextUpdateTime.getFullYear();
      const month = nextUpdateTime.getMonth() + 1;
      const date = nextUpdateTime.getDate();
      const hours = nextUpdateTime.getHours();
      const minutes = nextUpdateTime.getMinutes();

      return `${year}年${month}月${date}日${hours}時${minutes}分`;
    };
    const allSdsCheck = ref<boolean>(false);
    const showSdsDetailView = ref<boolean>(false);
    const selectedPdfDisplayOption = ref<string>('none');
    const pdfName = ref<string>('');
    const keywordList = ref<Array<string>>([]);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const materialFormItems = ref<Array<FormItem>>([]);
    const casFormItems = ref<Array<FormItem>>([]);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const isEditing = ref<boolean>(false);
    const statusIdList = ref<Array<number>>([...StatusId.values()]);
    const dynamicList = ref([]);
    const uploadedTotal = ref<number>(0);
    const lastCount = ref<number>(0);
    const companyFiles = ref<CompanySds[]>([]);
    const {
      sds,
      sdses,
      total,
      pdfBlob,
      fetchCompanySds,
      fetchCompanySdses,
      fetchSdsPdf,
      fetchCompanySdsesCount,
      fetchCompanySdsesCountWithCondition,
      updateCompanySds,
      deleteCompanySdses,
    } = useSdsComposable();
    const uploadingToCompletedStatusIdList = ref<Array<number>>([
      ...StatusId.uploadingToCompletedValues(),
    ]);

    watch(allSdsCheck, (next, prev) => {
      sdses.value.forEach((row) => (row.check = next));
    });

    const sdsSelectedBottomSheetCheckedSum = computed((): number => {
      return sdses.value.filter((row) => row.check === true).length;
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

    const showSdsDetail = async (item: any, index: number): Promise<void> => {
      // 一旦ビューを出す
      showSdsDetailView.value = true;
      isLoadingSds.value = true;

      await doFetchCompanySds(item.uuid);
      await doFetchPdf(item.uuid);

      selectedPdfDisplayOption.value = 'none';
      currentIndex.value = index;

      productFormItems.value.splice(0);
      productFormItems.value.push(
        ...sds.value.sds_products.map((x, idx) => {
          return {
            text: x.name,
            value: idx,
          };
        })
      );
      materialFormItems.value.splice(0);
      casFormItems.value.splice(0);
      for (const product of sds.value.sds_products) {
        for (const material of product.sds_section3.material_list) {
          materialFormItems.value.push({
            text: material.material_name,
            value: material.material_name,
          });
          for (const cas of material.cas_list) {
            casFormItems.value.push({
              text: cas.cas_number,
              value: cas.cas_number,
            });
          }
        }
      }

      isLoadingSds.value = false;
    };

    const showPdf = async (item): Promise<void> => {
      await doFetchPdf(item.uuid);

      selectedPdfDisplayOption.value = 'max';
      showSdsDetailView.value = false;
      pdfName.value = item.name;
    };

    const pdpageScalefApp = computed((): string => {
      return selectedPdfDisplayOption.value == 'max'
        ? 'page-width'
        : 'page-fit';
    });

    const doFetchPdf = async (sdsId: string): Promise<void> => {
      fetchSdsPdf({
        companyId: store.state.main.company.uuid,
        sdsId: sdsId,
      });
    };

    const doFetchCompanySds = async (sdsId: string): Promise<void> => {
      const res = await fetchCompanySds({
        sdsId: sdsId,
        companyId: store.state.main.company.uuid,
      });
    };

    const doFetchCompanySdses = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await fetchCompanySdses({
        limit: limit.value,
        page: page.value - 1,
        keywordList: keywordList.value,
        companyId: store.state.main.company.uuid,
        statusIdList: statusIdList.value,
      });

      isLoadingSdses.value = false;
    };

    const doFetchCompanySdsesCountWithCondition = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await fetchCompanySdsesCountWithCondition({
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        statusIdList: statusIdList.value,
      });

      isLoadingSdses.value = false;
    };

    const doFetchCompanySdsesCount = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await fetchCompanySdsesCount({
        companyId: store.state.main.company.uuid,
        keywordList: [],
      });

      isLoadingSdses.value = false;
    };

    const doDeleteCompanySds = async (sdsId: string): Promise<void> => {
      await deleteCompanySdses({
        companyId: store.state.main.company.uuid,
        form: {
          sds_uuid_list: [sdsId],
        },
      });
      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();
    };

    const doDeleteCompanySdses = async (): Promise<void> => {
      const checkedFileList = sdses.value.filter((row) => row.check === true);

      const res = await deleteCompanySdses({
        companyId: store.state.main.company.uuid,
        form: {
          sds_uuid_list: checkedFileList.map((x) => x.uuid),
        },
      });
      await doFetchCompanySdses();
      await doFetchCompanySdsesCount();
      await doFetchCompanySdsesCountWithCondition();
    };

    const doUpdateCompanySds = async (
      sdsId: string,
      data: SdsTable
    ): Promise<void> => {
      const res = await updateCompanySds(store.state.main.company.uuid, sdsId, {
        name: data.name,
        note: data.note,
        status_id: data.status_id,
        published_at: data.published_at,
        revised_at: data.revised_at,
        updated_by: store.state.main.userProfile.uuid,
        deleted_at: data.deleted_at,
        sds_section14: {
          id: data.sds_section14.id,
          sds_id: data.sds_section14.sds_id,
          un_number: data.sds_section14.un_number,
          deleted_at: data.sds_section14.deleted_at,
        },
        sds_section8_list: data.sds_section8_list.map((section8) => {
          return {
            id: section8.id,
            sds_id: section8.sds_id,
            skin_protection: section8.skin_protection,
            deleted_at: section8.deleted_at,
          };
        }),
        products: data.sds_products.map((x) => {
          return {
            id: x.id,
            sds_id: x.sds_id,
            name: x.name,
            deleted_at: x.deleted_at,
            sds_section1_importers: x.sds_section1_importers.map((im) => {
              return {
                id: im.id,
                sds_id: im.sds_id,
                sds_product_id: im.sds_product_id,
                name: im.name,
                phone: im.phone,
                address: im.address,
                email: im.email,
                deleted_at: im.deleted_at,
              };
            }),
            sds_section1_manufacturers: x.sds_section1_manufacturers.map(
              (im) => {
                return {
                  id: im.id,
                  sds_id: im.sds_id,
                  sds_product_id: im.sds_product_id,
                  name: im.name,
                  phone: im.phone,
                  address: im.address,
                  email: im.email,
                  deleted_at: im.deleted_at,
                };
              }
            ),
            sds_section2_ghs: {
              id: x.sds_section2_ghs.id,
              sds_id: x.sds_section2_ghs.sds_id,
              sds_product_id: x.sds_section2_ghs.sds_product_id,
              explosives: x.sds_section2_ghs.explosives,
              flammable_gases: x.sds_section2_ghs.flammable_gases,
              aerosols: x.sds_section2_ghs.aerosols,
              oxidizing_gases: x.sds_section2_ghs.oxidizing_gases,
              gases_under_pressure: x.sds_section2_ghs.gases_under_pressure,
              flammable_liquids: x.sds_section2_ghs.flammable_liquids,
              flammable_solids: x.sds_section2_ghs.flammable_solids,
              self_reactive: x.sds_section2_ghs.self_reactive,
              pyrophoric_liquids: x.sds_section2_ghs.pyrophoric_liquids,
              pyrophoric_solids: x.sds_section2_ghs.pyrophoric_solids,
              self_heating: x.sds_section2_ghs.self_heating,
              substances_and_mixtures:
                x.sds_section2_ghs.substances_and_mixtures,
              oxidizing_liquids: x.sds_section2_ghs.oxidizing_liquids,
              oxidizing_solids: x.sds_section2_ghs.oxidizing_solids,
              organic_peroxides: x.sds_section2_ghs.organic_peroxides,
              corrosive_to_metals: x.sds_section2_ghs.corrosive_to_metals,
              desensitized_explosives:
                x.sds_section2_ghs.desensitized_explosives,
              acute_toxicity_oral: x.sds_section2_ghs.acute_toxicity_oral,
              acute_toxicity_dermal: x.sds_section2_ghs.acute_toxicity_dermal,
              acute_toxicity_inhalation_gases:
                x.sds_section2_ghs.acute_toxicity_inhalation_gases,
              acute_toxicity_inhalation_vapours:
                x.sds_section2_ghs.acute_toxicity_inhalation_vapours,
              acute_toxicity_inhalation_dusts:
                x.sds_section2_ghs.acute_toxicity_inhalation_dusts,
              acute_toxicity_inhalation_mists:
                x.sds_section2_ghs.acute_toxicity_inhalation_mists,
              skin_corrosion_irritation:
                x.sds_section2_ghs.skin_corrosion_irritation,
              serious_eye_damage_irritation:
                x.sds_section2_ghs.serious_eye_damage_irritation,
              respiratory_sensitization:
                x.sds_section2_ghs.respiratory_sensitization,
              skin_sensitization: x.sds_section2_ghs.skin_sensitization,
              germ_cell_mutagenicity: x.sds_section2_ghs.germ_cell_mutagenicity,
              carcinogenicity: x.sds_section2_ghs.carcinogenicity,
              aspiration_hazard: x.sds_section2_ghs.aspiration_hazard,
              hazardous_to_the_aquatic_environment_acute:
                x.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
              hazardous_to_the_aquatic_environment_long_term:
                x.sds_section2_ghs
                  .hazardous_to_the_aquatic_environment_long_term,
              hazardous_to_the_ozone_layer:
                x.sds_section2_ghs.hazardous_to_the_ozone_layer,
              deleted_at: x.sds_section2_ghs.deleted_at,
            },
            sds_section2_label: {
              id: x.sds_section2_label.id,
              sds_id: x.sds_section2_label.sds_id,
              sds_product_id: x.sds_section2_label.sds_product_id,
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
              deleted_at: x.sds_section2_label.deleted_at,
            },
            sds_section2_ghs_reproductive_toxicities:
              x.sds_section2_ghs_reproductive_toxicities.map((r) => {
                return {
                  id: r.id,
                  sds_id: r.sds_id,
                  sds_product_id: r.sds_product_id,
                  text: r.text,
                  deleted_at: r.deleted_at,
                };
              }),
            sds_section2_ghs_toxicity_single_exposures:
              x.sds_section2_ghs_toxicity_single_exposures.map((r) => {
                return {
                  id: r.id,
                  sds_id: r.sds_id,
                  sds_product_id: r.sds_product_id,
                  text: r.text,
                  deleted_at: r.deleted_at,
                };
              }),
            sds_section2_ghs_toxicity_repeated_exposures:
              x.sds_section2_ghs_toxicity_repeated_exposures.map((r) => {
                return {
                  id: r.id,
                  sds_id: r.sds_id,
                  sds_product_id: r.sds_product_id,
                  text: r.text,
                  deleted_at: r.deleted_at,
                };
              }),
            sds_section3: {
              id: x.sds_section3.id,
              sds_id: x.sds_section3.sds_id,
              sds_product_id: x.sds_section3.sds_product_id,
              composition: x.sds_section3.composition,
              deleted_at: x.sds_section3.deleted_at,
              material_list: x.sds_section3.material_list.map((s3) => {
                return {
                  id: s3.id,
                  sds_id: s3.sds_id,
                  sds_section3_id: s3.sds_section3_id,
                  material_name: s3.material_name,
                  concentration: s3.concentration,
                  concentration_inequarity_sign_min:
                    s3.concentration_inequarity_sign_min,
                  concentration_inequarity_sign_max:
                    s3.concentration_inequarity_sign_max,
                  concentration_unit: s3.concentration_unit,
                  concentration_min: s3.concentration_min,
                  concentration_max: s3.concentration_max,
                  encs_number: s3.encs_number,
                  ishl_number: s3.ishl_number,
                  deleted_at: s3.deleted_at,
                  cas_list: s3.cas_list.map((cas) => {
                    return {
                      id: s3.id,
                      sds_id: s3.sds_id,
                      sds_section3_material_id: cas.sds_section3_material_id,
                      cas_number: cas.cas_number,
                      deleted_at: cas.deleted_at,
                    };
                  }),
                };
              }),
            },
            sds_section8_acgih_list: x.sds_section8_acgih_list.map(
              (section8) => {
                return {
                  id: section8.id,
                  sds_id: section8.sds_id,
                  sds_product_id: section8.sds_product_id,
                  category: section8.category,
                  concentration: section8.concentration,
                  concentration_unit: section8.concentration_unit,
                  concentration_note: section8.concentration_note,
                  amount: section8.amount,
                  amount_unit: section8.amount_unit,
                  amount_note: section8.amount_note,
                  other: section8.other,
                  deleted_at: section8.deleted_at,
                  material_list: section8.material_list.map((material) => {
                    return {
                      id: material.id,
                      sds_id: material.sds_id,
                      sds_section8_acgih_id: material.sds_section8_acgih_id,
                      material_name: material.material_name,
                      deleted_at: material.deleted_at,
                      cas_list: material.cas_list.map((cas) => {
                        return {
                          id: cas.id,
                          sds_id: cas.sds_id,
                          sds_section8_acgih_material_id:
                            cas.sds_section8_acgih_material_id,
                          cas_number: cas.cas_number,
                          deleted_at: cas.deleted_at,
                        };
                      }),
                    };
                  }),
                };
              }
            ),
            sds_section8_jsoh_list: x.sds_section8_jsoh_list.map((section8) => {
              return {
                id: section8.id,
                sds_id: section8.sds_id,
                sds_product_id: section8.sds_product_id,
                category_concentration: section8.category_concentration,
                category_dust: section8.category_dust,
                category_dust_respirable: section8.category_dust_respirable,
                concentration: section8.concentration,
                concentration_unit: section8.concentration_unit,
                concentration_note: section8.concentration_note,
                amount: section8.amount,
                amount_unit: section8.amount_unit,
                amount_note: section8.amount_note,
                other: section8.other,
                deleted_at: section8.deleted_at,
                material_list: section8.material_list.map((material) => {
                  return {
                    id: material.id,
                    sds_id: material.sds_id,
                    sds_section8_jsoh_id: material.sds_section8_jsoh_id,
                    material_name: material.material_name,
                    deleted_at: material.deleted_at,
                    cas_list: material.cas_list.map((cas) => {
                      return {
                        id: cas.id,
                        sds_id: cas.sds_id,
                        sds_section8_jsoh_material_id:
                          cas.sds_section8_jsoh_material_id,
                        cas_number: cas.cas_number,
                        deleted_at: cas.deleted_at,
                      };
                    }),
                  };
                }),
              };
            }),
            sds_section8_dnel_dmel_list: x.sds_section8_dnel_dmel_list.map(
              (section8) => {
                return {
                  id: section8.id,
                  sds_id: section8.sds_id,
                  sds_product_id: section8.sds_product_id,
                  category_user: section8.category_user,
                  category_term: section8.category_term,
                  category_dust_route: section8.category_dust_route,
                  category_measurement: section8.category_measurement,
                  concentration: section8.concentration,
                  concentration_unit: section8.concentration_unit,
                  concentration_note: section8.concentration_note,
                  amount: section8.amount,
                  amount_unit: section8.amount_unit,
                  amount_note: section8.amount_note,
                  other: section8.other,
                  deleted_at: section8.deleted_at,
                  material_list: section8.material_list.map((material) => {
                    return {
                      id: material.id,
                      sds_id: material.sds_id,
                      sds_section8_dnel_dmel_id:
                        material.sds_section8_dnel_dmel_id,
                      material_name: material.material_name,
                      deleted_at: material.deleted_at,
                      cas_list: material.cas_list.map((cas) => {
                        return {
                          id: cas.id,
                          sds_id: cas.sds_id,
                          sds_section8_dnel_dmel_material_id:
                            cas.sds_section8_dnel_dmel_material_id,
                          cas_number: cas.cas_number,
                          deleted_at: cas.deleted_at,
                        };
                      }),
                    };
                  }),
                };
              }
            ),
            sds_section9_list: x.sds_section9_list.map((s9) => {
              return {
                id: s9.id,
                sds_id: x.sds_id,
                sds_product_id: s9.sds_product_id,
                condition: s9.condition,
                flash_point: s9.flash_point,
                physical_condition: s9.physical_condition,
                form: s9.form,
                measurement_method: s9.measurement_method,
                deleted_at: s9.deleted_at,
                flash_point_list: [],
                boiling_point_list: [],
              };
            }),
            sds_section15_list: x.sds_section15_list.map((section15) => {
              return {
                id: section15.id,
                sds_id: section15.sds_id,
                sds_product_id: section15.sds_product_id,
                law: section15.law,
                regulation1: section15.regulation1,
                regulation2: section15.regulation2,
                regulation3: section15.regulation3,
                regulation4: section15.regulation4,
                regulation5: section15.regulation5,
                applicable: section15.applicable,
                deleted_at: section15.deleted_at,
                material_list: section15.material_list.map((material) => {
                  return {
                    id: material.id,
                    sds_id: material.sds_id,
                    sds_section15_id: material.sds_section15_id,
                    material_name: material.material_name,
                    deleted_at: material.deleted_at,
                    cas_list: material.cas_list.map((cas) => {
                      return {
                        id: cas.id,
                        sds_id: cas.sds_id,
                        sds_section15_material_id:
                          cas.sds_section15_material_id,
                        cas_number: cas.cas_number,
                        deleted_at: cas.deleted_at,
                      };
                    }),
                  };
                }),
              };
            }),
          };
        }),
      });
      if (res) {
        await doFetchCompanySds(data.uuid);
        await doFetchCompanySdses();
        await doFetchCompanySdsesCount();
        await doFetchCompanySdsesCountWithCondition();
      }
    };

    const downloadExportData = (): void => {
      const params = new URLSearchParams(location.href.split('?')[1]);
      const isExport = params.get('export');

      if (!!isExport) {
        const link = document.createElement('a');
        const bucket = params.get('bucket');
        const companyId = params.get('companyId');
        const filename = params.get('filename');
        const query = {
          'X-Goog-Algorithm': params.get('X-Goog-Algorithm') ?? '',
          'X-Goog-Credential': params.get('X-Goog-Credential') ?? '',
          'X-Goog-Date': params.get('X-Goog-Date') ?? '',
          'X-Goog-Expires': params.get('X-Goog-Expires') ?? '',
          'X-Goog-SignedHeaders': params.get('X-Goog-SignedHeaders') ?? '',
          'X-Goog-Signature': params.get('X-Goog-Signature') ?? '',
        };
        const urlSearchParam = new URLSearchParams(query).toString();
        const url = `https://storage.googleapis.com/${bucket}/export/${companyId}/${filename}?${urlSearchParam}`;
        link.href = url;
        link.download = `SDS一覧.xlsx`;
        link.click();
      }
    };

    const cancelEdit = async (sdsId: string): Promise<void> => {
      isLoadingSds.value = true;

      await doFetchCompanySds(sdsId);

      productFormItems.value.splice(0);
      productFormItems.value.push(
        ...sds.value.sds_products.map((x, idx) => {
          return {
            text: x.name,
            value: idx,
          };
        })
      );
      materialFormItems.value.splice(0);
      casFormItems.value.splice(0);
      for (const product of sds.value.sds_products) {
        for (const material of product.sds_section3.material_list) {
          materialFormItems.value.push({
            text: material.material_name,
            value: material.material_name,
          });
          for (const cas of material.cas_list) {
            casFormItems.value.push({
              text: cas.cas_number,
              value: cas.cas_number,
            });
          }
        }
      }

      isLoadingSds.value = false;
    };

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = '編集中の作業は保存されませんが、よろしいですか？';
      }
    };

    const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
      const res = await dispatchGetCompanySdsesCount(store, {
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        statusIdList: uploadingToCompletedStatusIdList.value,
      });
      if (res) {
        uploadedTotal.value = res.data.total;
      }
    };

    const fetchDynamicList = async () => {
      const res = await dispatchGetDynamicList(store, {
        dynamicListId: router.currentRoute.params.id,
      });
      if (res && res.data) {
        dynamicList.value = res.data;
        lastCount.value = res.data.last_count;
      }
    };

    const fetchDynamicListResults = async (): Promise<void> => {
      isLoadingSdses.value = true;
      companyFiles.value.splice(0);

      const res = await dispatchGetDynamicListResults(store, {
        dynamicListId: router.currentRoute.params.id,
      });
      if (res) {
        total.value = res.data.total;
        companyFiles.value.splice(0);
        companyFiles.value.push(
          ...res.data.map((x) => {
            return {
              id: x.id,
              dynamic_list_id: x.dynamic_list_id,
              uuid: x.sds.uuid,
              name: x.sds.name,
              note: x.sds.note,
              sds_products: x.sds.sds_products,
              revised_at: x.sds.revised_at,
              updated_at: x.updated_at,
            };
          })
        );
      }

      isLoadingSdses.value = false;
    };

    const exportDynamicListResults = async (): Promise<void> => {
      const dynamicListId = router.currentRoute.params.id;
      const res = await dispatchGetExportDynamicListResults(store, {
        dynamicListId: dynamicListId,
      });
      if (res) {
        const blob = new Blob([res.data], {
          type: 'application/vnd.openxmlformats-officedocument.spreadsheetml.sheet',
        });
        const link = document.createElement('a');
        link.href = URL.createObjectURL(blob);
        link.download = `export_link_${dynamicListId}.xlsx`;
        document.body.appendChild(link);

        link.click();

        document.body.removeChild(link);
      }
    };

    onMounted(async (): Promise<void> => {
      downloadExportData();
      window.onbeforeunload = confirmSave;

      if (router.currentRoute.query.uuid) {
        keywordList.value.push(router.currentRoute.query.name);

        await fetchDynamicList();
        await fetchDynamicListResults();
        await fetchCompanySdsesCountWithAll();

        currentIndex.value = companyFiles.value.findIndex(
          (x) => x.uuid === router.currentRoute.query.uuid
        );
        const item = companyFiles.value.find(
          (x) => x.uuid === router.currentRoute.query.uuid
        );
        if (item) {
          showSdsDetail(item, companyFiles.value.indexOf(item));
        }
      } else {
        await fetchDynamicList();
        await fetchDynamicListResults();
        await fetchCompanySdsesCountWithAll();
      }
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
      sds,
      sdses,
      isLoadingSdses,
      isLoadingSds,
      isEditing,
      showSdsDetailView,
      pdpageScalefApp,
      productFormItems,
      materialFormItems,
      casFormItems,
      selectedPdfDisplayOption,
      showPrevSds,
      showNextSds,
      hasPrevSds,
      hasNextSds,
      showPdf,
      showSdsDetail,
      doDeleteCompanySds,
      doDeleteCompanySdses,
      doUpdateCompanySds,
      cancelEdit,
      resetPagenation,
      resetSearchForm,
      doFetchCompanySdses,
      doFetchCompanySdsesCount,
      doFetchCompanySdsesCountWithCondition,
      doFetchCompanySds,
      doFetchPdf,
      downloadExportData,
      fetchCompanySdsesCountWithAll,
      fetchDynamicList,
      fetchDynamicListResults,
      dynamicList,
      formatToDate,
      exportDynamicListResults,
      uploadedTotal,
      lastCount,
      companyFiles,
      nextUpdateDate,
    };
  },
});
</script>
<style lang="scss" scoped>
.transparent-table {
  background: transparent !important;
  box-shadow: none !important;
  width: 100%;
}

.v-data-table__wrapper {
  overflow-x: auto;
}
.transparent-table td,
.transparent-table th {
  padding: 10px !important; // 上下のpaddingを調整
}
.font-bold {
  font-weight: 900;
}

.new-label {
  color: #fff;
  background-color: #0f8277;
  padding: 1px 5px;
  font-size: 0.7rem;
  margin-right: 5px;
  border-radius: 5px;
}
.description-text {
  white-space: pre-line;
}
</style>
