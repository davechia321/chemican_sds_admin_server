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
    </v-main>
    <SdsTableDrawer
      v-if="showSdsDetailView"
      :isEditing.sync="isEditing"
      :isLoadingSds="isLoadingSds"
      :statusList="statusList"
      :showSdsDetailView.sync="showSdsDetailView"
      :pdf="pdfBlob"
      :uuid="sdsDetailItem.uuid"
      :statusId.sync="sdsDetailItem.status_id"
      :publishedAt.sync="sdsDetailItem.published_at"
      :revisedAt.sync="sdsDetailItem.revised_at"
      :createdAt="sdsDetailItem.created_at"
      :updatedAt="sdsDetailItem.updated_at"
      :fileName.sync="sdsDetailItem.name"
      :check="sdsDetailItem.check"
      :products.sync="sdsDetailItem.sds_products"
      :note.sync="sdsDetailItem.note"
      :sdsSection8List.sync="sdsDetailItem.sds_section8_list"
      :unNumber.sync="sdsDetailItem.sds_section14.un_number"
      :hasPrevSds="hasPrevSds"
      :hasNextSds="hasNextSds"
      :productFormItems.sync="productFormItems"
      :materialFormItems.sync="materialFormItems"
      :casFormItems.sync="casFormItems"
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="updateCompanySds(sdsDetailItem.uuid, sdsDetailItem)"
      @deleteCompanySds="deleteCompanySds(sdsDetailItem.uuid)"
      @cancelEdit="cancelEdit(sdsDetailItem.uuid)"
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
import { formatToDate } from '@/lib/formatter';
import router from '@/router';
import {
  dispatchDeleteCompanySdses,
  dispatchGetCompanySds,
  dispatchGetCompanySdsPdf,
  dispatchGetCompanySdses,
  dispatchGetCompanySdsesCount,
  dispatchUpdateCompanySds,
  dispatchGetDynamicListResults,
  dispatchGetExportDynamicListResults,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import DynamicListResultTable from '@/views/components/views/dashboard/DynamicListResultTable.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsSearchForm from '@/views/components/views/dashboard/SdsSearchForm.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';
import { dispatchGetDynamicList } from '@/store/main/actionsMain';

export interface CompanySds extends Sds {
  check: boolean;
}

export default defineComponent({
  components: {
    BottomSheet,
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

    const lastCount = ref<number>(0);
    const allSdsCheck = ref<boolean>(false);
    const showSdsDetailView = ref<boolean>(false);
    const selectedPdfDisplayOption = ref<string>('none');
    const pdfBlob = ref<string>('');
    const pdfName = ref<string>('');
    const companyFiles = ref<CompanySds[]>([]);
    const keywordList = ref<Array<string>>([]);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const materialFormItems = ref<Array<FormItem>>([]);
    const casFormItems = ref<Array<FormItem>>([]);
    const total = ref<number>(0);
    const uploadedTotal = ref<number>(0);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const isEditing = ref<boolean>(false);
    const statusIdList = ref<Array<number>>([...StatusId.values()]);
    const dynamicList = ref([]);
    const uploadingToCompletedStatusIdList = ref<Array<number>>([
      ...StatusId.uploadingToCompletedValues(),
    ]);

    watch(allSdsCheck, (next, prev) => {
      companyFiles.value.forEach((row) => (row.check = next));
    });

    const sdsSelectedBottomSheetCheckedSum = computed((): number => {
      return companyFiles.value.filter((row) => row.check === true).length;
    });

    const sdsDetailItem = reactive<CompanySds>({ ...NewSds, check: false });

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

      sdsDetailItem.sds_section8_list = item.sds_section8_list;

      sdsDetailItem.sds_section14 = item.sds_section14;

      sdsDetailItem.created_at = item.created_at;
      sdsDetailItem.updated_at = item.updated_at;
      sdsDetailItem.deleted_at = item.deleted_at;

      sdsDetailItem.sds_products = item.sds_products.map((x) => {
        return {
          id: x.id,
          sds_id: x.sds_id,
          name: x.name,
          created_at: x.created_at,
          updated_at: x.updated_at,
          deleted_at: x.deleted_at,
          sds_section2_ghs: {
            id: x.sds_section2_ghs.id,
            sds_id: x.sds_section2_ghs.sds_id,
            sds_product_id: x.sds_section2_ghs.sds_product_id,
            explosives: x.sds_section2_ghs.explosives,
            flammableGases: x.sds_section2_ghs.flammable_gases,
            aerosols: x.sds_section2_ghs.aerosols,
            oxidizingGases: x.sds_section2_ghs.oxidizing_gases,
            gasesUnderPressure: x.sds_section2_ghs.gases_under_pressure,
            flammableLiquids: x.sds_section2_ghs.flammable_liquids,
            flammableSolids: x.sds_section2_ghs.flammable_solids,
            selfReactive: x.sds_section2_ghs.self_reactive,
            pyrophoricLiquids: x.sds_section2_ghs.pyrophoric_liquids,
            pyrophoricSolids: x.sds_section2_ghs.pyrophoric_solids,
            selfHeating: x.sds_section2_ghs.self_heating,
            substancesAndMixtures: x.sds_section2_ghs.substances_and_mixtures,
            oxidizingLiquids: x.sds_section2_ghs.oxidizing_liquids,
            oxidizingSolids: x.sds_section2_ghs.oxidizing_solids,
            organicPeroxides: x.sds_section2_ghs.organic_peroxides,
            corrosiveToMetals: x.sds_section2_ghs.corrosive_to_metals,
            desensitizedExplosives: x.sds_section2_ghs.desensitized_explosives,
            acuteToxicityOral: x.sds_section2_ghs.acute_toxicity_oral,
            acuteToxicityDermal: x.sds_section2_ghs.acute_toxicity_dermal,
            acuteToxicityInhalationGases:
              x.sds_section2_ghs.acute_toxicity_inhalation_gases,
            acuteToxicityInhalationVapours:
              x.sds_section2_ghs.acute_toxicity_inhalation_vapours,
            acuteToxicityInhalationDusts:
              x.sds_section2_ghs.acute_toxicity_inhalation_dusts,
            acuteToxicityInhalationMists:
              x.sds_section2_ghs.acute_toxicity_inhalation_mists,
            skinCorrosionIrritation:
              x.sds_section2_ghs.skin_corrosion_irritation,
            seriousEyeDamageIrritation:
              x.sds_section2_ghs.serious_eye_damage_irritation,
            respiratorySensitization:
              x.sds_section2_ghs.respiratory_sensitization,
            skinSensitization: x.sds_section2_ghs.skin_sensitization,
            germCellMutagenicity: x.sds_section2_ghs.germ_cell_mutagenicity,
            carcinogenicity: x.sds_section2_ghs.carcinogenicity,
            aspirationHazard: x.sds_section2_ghs.aspiration_hazard,
            hazardousToTheAquaticEnvironmentAcute:
              x.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute,
            hazardousToTheAquaticEnvironmentLongTerm:
              x.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term,
            hazardousToTheOzoneLayer:
              x.sds_section2_ghs.hazardous_to_the_ozone_layer,
            created_at: x.sds_section2_ghs.created_at,
            updated_at: x.sds_section2_ghs.updated_at,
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
            created_at: x.sds_section2_label.created_at,
            updated_at: x.sds_section2_label.updated_at,
            deleted_at: x.sds_section2_label.deleted_at,
          },
          sds_section2_ghs_reproductive_toxicities:
            x.sds_section2_ghs_reproductive_toxicities.map((r) => {
              return {
                text: r.text,
                id: r.id,
                sds_id: r.sds_id,
                sds_product_id: r.sds_product_id,
                created_at: r.created_at,
                updated_at: r.updated_at,
                deleted_at: r.deleted_at,
              };
            }),
          sds_section2_ghs_toxicity_single_exposures:
            x.sds_section2_ghs_toxicity_single_exposures.map((r) => {
              return {
                text: r.text,
                id: r.id,
                sds_id: r.sds_id,
                sds_product_id: r.sds_product_id,
                created_at: r.created_at,
                updated_at: r.updated_at,
                deleted_at: r.deleted_at,
              };
            }),
          sds_section2_ghs_toxicity_repeated_exposures:
            x.sds_section2_ghs_toxicity_repeated_exposures.map((r) => {
              return {
                text: r.text,
                id: r.id,
                sds_id: r.sds_id,
                sds_product_id: r.sds_product_id,
                created_at: r.created_at,
                updated_at: r.updated_at,
                deleted_at: r.deleted_at,
              };
            }),
          sds_section3_list: x.sds_section3_list.map((s3) => {
            return {
              id: s3.id,
              sds_id: s3.sds_id,
              sds_product_id: s3.sds_product_id,
              material_name: s3.material_name,
              concentration: s3.concentration,
              encs_number: s3.encs_number,
              ishl_number: s3.ishl_number,
              created_at: s3.created_at,
              updated_at: s3.updated_at,
              deleted_at: s3.deleted_at,
              sds_section3_cas_list: s3.sds_section3_cas_list.map((cas) => {
                return {
                  id: cas.id,
                  sds_id: cas.sds_id,
                  sds_section3_id: cas.sds_section3_id,
                  cas_number: cas.cas_number,
                  created_at: cas.created_at,
                  updated_at: cas.updated_at,
                  deleted_at: cas.deleted_at,
                };
              }),
            };
          }),
          sds_section8_acgih_list: x.sds_section8_acgih_list.map((section8) => {
            return {
              id: section8.id,
              sds_id: section8.sds_id,
              sds_product_id: section8.sds_product_id,
              category: section8.category,
              ppm: section8.ppm,
              amount: section8.amount,
              other: section8.other,
              created_at: section8.created_at,
              updated_at: section8.updated_at,
              deleted_at: section8.deleted_at,
              material_list: section8.material_list.map((material) => {
                return {
                  id: material.id,
                  sds_id: material.sds_id,
                  sds_section8_acgih_id: material.sds_section8_acgih_id,
                  material_name: material.material_name,
                  created_at: material.created_at,
                  updated_at: material.updated_at,
                  deleted_at: material.deleted_at,
                  cas_list: material.cas_list.map((cas) => {
                    return {
                      id: cas.id,
                      sds_id: cas.sds_id,
                      sds_section8_acgih_material_id:
                        cas.sds_section8_acgih_material_id,
                      cas_number: cas.cas_number,
                      created_at: cas.created_at,
                      updated_at: cas.updated_at,
                      deleted_at: cas.deleted_at,
                    };
                  }),
                };
              }),
            };
          }),
          sds_section8_jsoh_list: x.sds_section8_jsoh_list.map((section8) => {
            return {
              id: section8.id,
              sds_id: section8.sds_id,
              sds_product_id: section8.sds_product_id,
              category_concentration: section8.category_concentration,
              category_dust: section8.category_dust,
              category_dust_respirable: section8.category_dust_respirable,
              ppm: section8.ppm,
              amount: section8.amount,
              other: section8.other,
              created_at: section8.created_at,
              updated_at: section8.updated_at,
              deleted_at: section8.deleted_at,
              material_list: section8.material_list.map((material) => {
                return {
                  id: material.id,
                  sds_id: material.sds_id,
                  sds_section8_jsoh_id: material.sds_section8_jsoh_id,
                  material_name: material.material_name,
                  created_at: material.created_at,
                  updated_at: material.updated_at,
                  deleted_at: material.deleted_at,
                  cas_list: material.cas_list.map((cas) => {
                    return {
                      id: cas.id,
                      sds_id: cas.sds_id,
                      sds_section8_jsoh_material_id:
                        cas.sds_section8_jsoh_material_id,
                      cas_number: cas.cas_number,
                      created_at: cas.created_at,
                      updated_at: cas.updated_at,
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
                ppm: section8.ppm,
                amount: section8.amount,
                other: section8.other,
                created_at: section8.created_at,
                updated_at: section8.updated_at,
                deleted_at: section8.deleted_at,
                material_list: section8.material_list.map((material) => {
                  return {
                    id: material.id,
                    sds_id: material.sds_id,
                    sds_section8_dnel_dmel_id:
                      material.sds_section8_dnel_dmel_id,
                    material_name: material.material_name,
                    created_at: material.created_at,
                    updated_at: material.updated_at,
                    deleted_at: material.deleted_at,
                    cas_list: material.cas_list.map((cas) => {
                      return {
                        id: cas.id,
                        sds_id: cas.sds_id,
                        sds_section8_dnel_dmel_material_id:
                          cas.sds_section8_dnel_dmel_material_id,
                        cas_number: cas.cas_number,
                        created_at: cas.created_at,
                        updated_at: cas.updated_at,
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
              sds_id: s9.sds_id,
              sds_product_id: s9.sds_product_id,
              condition: s9.condition,
              flash_point: s9.flash_point,
              physical_condition: s9.physical_condition,
              form: s9.form,
              measurement_method: s9.measurement_method,
              created_at: s9.created_at,
              updated_at: s9.updated_at,
              deleted_at: s9.deleted_at,
            };
          }),
          sds_section15_list: x.sds_section15_list.map((s15) => {
            return {
              id: s15.id,
              sds_id: s15.sds_id,
              sds_product_id: s15.sds_product_id,
              law: s15.law,
              regulation1: s15.regulation1,
              regulation2: s15.regulation2,
              regulation3: s15.regulation3,
              regulation4: s15.regulation4,
              regulation5: s15.regulation5,
              applicable: s15.applicable,
              created_at: s15.created_at,
              updated_at: s15.updated_at,
              deleted_at: s15.deleted_at,
              material_list: s15.material_list.map((material) => {
                return {
                  id: material.id,
                  sds_id: material.sds_id,
                  sds_section15_id: material.sds_section15_id,
                  material_name: material.material_name,
                  created_at: material.created_at,
                  updated_at: material.updated_at,
                  deleted_at: material.deleted_at,
                  cas_list: material.cas_list.map((cas) => {
                    return {
                      id: cas.id,
                      sds_id: cas.sds_id,
                      sds_section15_material_id: cas.sds_section15_material_id,
                      cas_number: cas.cas_number,
                      created_at: cas.created_at,
                      updated_at: cas.updated_at,
                      deleted_at: cas.deleted_at,
                    };
                  }),
                };
              }),
            };
          }),
          sds_section1_importers: x.sds_section1_importers.map((im) => {
            return {
              id: im.id,
              sds_id: im.sds_id,
              sds_product_id: im.sds_product_id,
              name: im.name,
              phone: im.phone,
              address: im.address,
              created_at: im.created_at,
              updated_at: im.updated_at,
              deleted_at: im.deleted_at,
            };
          }),
          sds_section1_manufacturers: x.sds_section1_manufacturers.map((im) => {
            return {
              id: im.id,
              sds_id: im.sds_id,
              sds_product_id: im.sds_product_id,
              name: im.name,
              phone: im.phone,
              address: im.address,
              created_at: im.created_at,
              updated_at: im.updated_at,
              deleted_at: im.deleted_at,
            };
          }),
        };
      });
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
      materialFormItems.value.splice(0);
      casFormItems.value.splice(0);
      for (const product of sdsDetailItem.sds_products) {
        for (const section3 of product.sds_section3_list) {
          materialFormItems.value.push({
            text: section3.material_name,
            value: section3.material_name,
          });
          for (const cas of section3.sds_section3_cas_list) {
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
      await fetchPdfData(item.uuid);

      selectedPdfDisplayOption.value = 'max';
      showSdsDetailView.value = false;
      pdfName.value = item.name;
    };

    const pdpageScalefApp = computed((): string => {
      return selectedPdfDisplayOption.value == 'max'
        ? 'page-width'
        : 'page-fit';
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
      isLoadingSdses.value = true;
      companyFiles.value.splice(0);

      const res = await dispatchGetCompanySdses(store, {
        limit: limit.value,
        page: page.value - 1,
        keywordList: keywordList.value,
        companyId: store.state.main.company.uuid,
        statusIdList: statusIdList.value,
      });
      if (res) {
        companyFiles.value.splice(0);
        companyFiles.value.push(
          ...res.data.sdses.map((x) => {
            return { ...x, check: false };
          })
        );
      }

      isLoadingSdses.value = false;
    };

    const fetchCompanySdsesCountWithCondition = async (): Promise<void> => {
      isLoadingSdses.value = true;

      const res = await dispatchGetCompanySdsesCount(store, {
        companyId: store.state.main.company.uuid,
        keywordList: keywordList.value,
        statusIdList: statusIdList.value,
      });
      if (res) {
        total.value = res.data.total;
      }

      isLoadingSdses.value = false;
    };

    const fetchCompanySdsesCount = async (): Promise<void> => {
      isLoadingSdses.value = true;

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

      isLoadingSdses.value = false;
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
        await fetchCompanySdsesCountWithCondition();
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
          published_at: data.published_at,
          revised_at: data.revised_at,
          un_number: data.sds_section14.un_number,
          updated_by: store.state.main.userProfile.uuid,
          sds_section14: {
            id: data.sds_section14.id,
            un_number: data.sds_section14.un_number,
          },
          sds_section8_list: data.sds_section8_list.map((section8) => {
            return {
              id: section8.id,
              skin_protection: section8.skin_protection,
              deleted_at: section8.deleted_at,
            };
          }),
          products: data.sds_products.map((x) => {
            return {
              id: x.id,
              name: x.name,
              deleted_at: x.deleted_at,
              importers: x.sds_section1_importers.map((im) => {
                return {
                  id: im.id,
                  sds_product_id: im.sds_product_id,
                  name: im.name,
                  phone: im.phone,
                  address: im.address,
                  deleted_at: im.deleted_at,
                };
              }),
              manufacturers: x.sds_section1_manufacturers.map((im) => {
                return {
                  id: im.id,
                  sds_product_id: im.sds_product_id,
                  name: im.name,
                  phone: im.phone,
                  address: im.address,
                  deleted_at: im.deleted_at,
                };
              }),
              sds_section2_ghs: {
                id: x.sds_section2_ghs.id,
                sds_product_id: x.sds_section2_ghs.sds_product_id,
                explosives: x.sds_section2_ghs.explosives,
                flammable_gases: x.sds_section2_ghs.flammableGases,
                aerosols: x.sds_section2_ghs.aerosols,
                oxidizing_gases: x.sds_section2_ghs.oxidizingGases,
                gases_under_pressure: x.sds_section2_ghs.gasesUnderPressure,
                flammable_liquids: x.sds_section2_ghs.flammableLiquids,
                flammable_solids: x.sds_section2_ghs.flammableSolids,
                self_reactive: x.sds_section2_ghs.selfReactive,
                pyrophoric_liquids: x.sds_section2_ghs.pyrophoricLiquids,
                pyrophoric_solids: x.sds_section2_ghs.pyrophoricSolids,
                self_heating: x.sds_section2_ghs.selfHeating,
                substances_and_mixtures:
                  x.sds_section2_ghs.substancesAndMixtures,
                oxidizing_liquids: x.sds_section2_ghs.oxidizingLiquids,
                oxidizing_solids: x.sds_section2_ghs.oxidizingSolids,
                organic_peroxides: x.sds_section2_ghs.organicPeroxides,
                corrosive_to_metals: x.sds_section2_ghs.corrosiveToMetals,
                desensitized_explosives:
                  x.sds_section2_ghs.desensitizedExplosives,
                acute_toxicity_oral: x.sds_section2_ghs.acuteToxicityOral,
                acute_toxicity_dermal: x.sds_section2_ghs.acuteToxicityDermal,
                acute_toxicity_inhalation_gases:
                  x.sds_section2_ghs.acuteToxicityInhalationGases,
                acute_toxicity_inhalation_vapours:
                  x.sds_section2_ghs.acuteToxicityInhalationVapours,
                acute_toxicity_inhalation_dusts:
                  x.sds_section2_ghs.acuteToxicityInhalationDusts,
                acute_toxicity_inhalation_mists:
                  x.sds_section2_ghs.acuteToxicityInhalationMists,
                skin_corrosion_irritation:
                  x.sds_section2_ghs.skinCorrosionIrritation,
                serious_eye_damage_irritation:
                  x.sds_section2_ghs.seriousEyeDamageIrritation,
                respiratory_sensitization:
                  x.sds_section2_ghs.respiratorySensitization,
                skin_sensitization: x.sds_section2_ghs.skinSensitization,
                germ_cell_mutagenicity: x.sds_section2_ghs.germCellMutagenicity,
                carcinogenicity: x.sds_section2_ghs.carcinogenicity,
                aspiration_hazard: x.sds_section2_ghs.aspirationHazard,
                hazardous_to_the_aquatic_environment_acute:
                  x.sds_section2_ghs.hazardousToTheAquaticEnvironmentAcute,
                hazardous_to_the_aquatic_environment_long_term:
                  x.sds_section2_ghs.hazardousToTheAquaticEnvironmentLongTerm,
                hazardous_to_the_ozone_layer:
                  x.sds_section2_ghs.hazardousToTheOzoneLayer,
                deleted_at: x.sds_section2_ghs.deleted_at,
              },
              sds_section2_label: {
                id: x.sds_section2_label.id,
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
                    text: r.text,
                    sds_product_id: r.sds_product_id,
                    deleted_at: r.deleted_at,
                  };
                }),
              sds_section2_ghs_toxicity_single_exposures:
                x.sds_section2_ghs_toxicity_single_exposures.map((r) => {
                  return {
                    id: r.id,
                    text: r.text,
                    sds_product_id: r.sds_product_id,
                    deleted_at: r.deleted_at,
                  };
                }),
              sds_section2_ghs_toxicity_repeated_exposures:
                x.sds_section2_ghs_toxicity_repeated_exposures.map((r) => {
                  return {
                    id: r.id,
                    text: r.text,
                    sds_product_id: r.sds_product_id,
                    deleted_at: r.deleted_at,
                  };
                }),
              sds_section3_list: x.sds_section3_list.map((s3) => {
                return {
                  id: s3.id,
                  sds_product_id: s3.sds_product_id,
                  material_name: s3.material_name,
                  concentration: s3.concentration,
                  encs_number: s3.encs_number,
                  ishl_number: s3.ishl_number,
                  deleted_at: s3.deleted_at,
                  sds_section3_cas_list: s3.sds_section3_cas_list.map((cas) => {
                    return {
                      id: s3.id,
                      sds_section3_id: cas.sds_section3_id,
                      cas_number: cas.cas_number,
                      deleted_at: cas.deleted_at,
                    };
                  }),
                };
              }),
              sds_section9_list: x.sds_section9_list.map((s9) => {
                return {
                  id: s9.id,
                  sds_product_id: s9.sds_product_id,
                  condition: s9.condition,
                  flash_point: s9.flash_point,
                  physical_condition: s9.physical_condition,
                  form: s9.form,
                  measurement_method: s9.measurement_method,
                  deleted_at: s9.deleted_at,
                };
              }),
              sds_section8_acgih_list: x.sds_section8_acgih_list.map(
                (section8) => {
                  return {
                    id: section8.id,
                    sds_id: section8.sds_id,
                    sds_product_id: section8.sds_product_id,
                    category: section8.category,
                    ppm: section8.ppm,
                    amount: section8.amount,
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
              sds_section8_jsoh_list: x.sds_section8_jsoh_list.map(
                (section8) => {
                  return {
                    id: section8.id,
                    sds_product_id: section8.sds_product_id,
                    category_concentration: section8.category_concentration,
                    category_dust: section8.category_dust,
                    category_dust_respirable: section8.category_dust_respirable,
                    ppm: section8.ppm,
                    amount: section8.amount,
                    other: section8.other,
                    deleted_at: section8.deleted_at,
                    material_list: section8.material_list.map((material) => {
                      return {
                        id: material.id,
                        sds_section8_jsoh_id: material.sds_section8_jsoh_id,
                        material_name: material.material_name,
                        deleted_at: material.deleted_at,
                        cas_list: material.cas_list.map((cas) => {
                          return {
                            id: cas.id,
                            sds_section8_jsoh_material_id:
                              cas.sds_section8_jsoh_material_id,
                            cas_number: cas.cas_number,
                            deleted_at: cas.deleted_at,
                          };
                        }),
                      };
                    }),
                  };
                }
              ),
              sds_section8_dnel_dmel_list: x.sds_section8_dnel_dmel_list.map(
                (section8) => {
                  return {
                    id: section8.id,
                    sds_product_id: section8.sds_product_id,
                    category_user: section8.category_user,
                    category_term: section8.category_term,
                    category_dust_route: section8.category_dust_route,
                    category_measurement: section8.category_measurement,
                    ppm: section8.ppm,
                    amount: section8.amount,
                    other: section8.other,
                    deleted_at: section8.deleted_at,
                    material_list: section8.material_list.map((material) => {
                      return {
                        id: material.id,
                        sds_section8_dnel_dmel_id:
                          material.sds_section8_dnel_dmel_id,
                        material_name: material.material_name,
                        deleted_at: material.deleted_at,
                        cas_list: material.cas_list.map((cas) => {
                          return {
                            id: cas.id,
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
              sds_section15_list: x.sds_section15_list.map((section15) => {
                return {
                  id: section15.id,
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
                      sds_section15_id: material.sds_section15_id,
                      material_name: material.material_name,
                      deleted_at: material.deleted_at,
                      cas_list: material.cas_list.map((cas) => {
                        return {
                          id: cas.id,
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
        },
      });
      if (res) {
        await fetchCompanySds(data.uuid);
        await fetchCompanySdses();
        await fetchCompanySdsesCount();
        await fetchCompanySdsesCountWithCondition();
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

      await fetchCompanySds(sdsId);

      productFormItems.value.splice(0);
      productFormItems.value.push(
        ...sdsDetailItem.sds_products.map((x, idx) => {
          return {
            text: x.name,
            value: idx,
          };
        })
      );
      materialFormItems.value.splice(0);
      casFormItems.value.splice(0);
      for (const product of sdsDetailItem.sds_products) {
        for (const section3 of product.sds_section3_list) {
          materialFormItems.value.push({
            text: section3.material_name,
            value: section3.material_name,
          });
          for (const cas of section3.sds_section3_cas_list) {
            casFormItems.value.push({
              text: cas.cas_number,
              value: cas.cas_number,
            });
          }
        }
      }

      isLoadingSds.value = false;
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

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = '編集中の作業は保存されませんが、よろしいですか？';
      }
    };

    onMounted(async (): Promise<void> => {
      downloadExportData();
      window.onbeforeunload = confirmSave;
      await fetchCompanySdses();
      await fetchCompanySdsesCount();
      await fetchCompanySdsesCountWithCondition();
      await fetchDynamicList();
      await fetchDynamicListResults();
      await fetchCompanySdsesCountWithAll();

      if (router.currentRoute.query.uuid) {
        currentIndex.value = companyFiles.value.findIndex(
          (x) => x.uuid === router.currentRoute.query.uuid
        );
        const item = companyFiles.value.find(
          (x) => x.uuid === router.currentRoute.query.uuid
        );
        if (item) {
          showSdsDetail(item, companyFiles.value.indexOf(item));
        }
      }
    });

    return {
      nextUpdateDate,
      lastCount,
      keywordList,
      pdfBlob,
      pdfName,
      limit,
      total,
      uploadedTotal,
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
      materialFormItems,
      casFormItems,
      selectedPdfDisplayOption,
      showPrevSds,
      showNextSds,
      hasPrevSds,
      hasNextSds,
      showPdf,
      showSdsDetail,
      deleteCompanySds,
      deleteCompanySdses,
      updateCompanySds,
      cancelEdit,
      resetPagenation,
      resetSearchForm,
      fetchCompanySdses,
      fetchCompanySdsesCount,
      fetchCompanySdsesCountWithCondition,
      fetchCompanySdsesCountWithAll,
      fetchCompanySds,
      fetchPdfData,
      fetchDynamicList,
      downloadExportData,
      dynamicList,
      formatToDate,
      exportDynamicListResults,
      uploadingToCompletedStatusIdList,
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
