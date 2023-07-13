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
            @change="resetPagenation(), fetchSdses()"
          />

          <v-btn
            class="ml-5 custom-form-item"
            outlined
            :disabled="isLoadingSdses"
            @click="resetPagenation(), fetchSdses()"
          >
            検索する
          </v-btn>
          <v-btn
            class="ml-5 custom-form-item"
            outlined
            :disabled="isLoadingSdses"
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
            <AdminSdsTable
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
              :fileName="pdfName"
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
      @showPrevSds="showPrevSds"
      @showNextSds="showNextSds"
      @updateCompanySds="updateSds(sds.uuid, sds)"
      @deleteCompanySds="deleteSds(sds.uuid)"
      @cancelEdit="fetchSds(sds.uuid)"
    />
  </div>
</template>

<script lang="ts">
import { computed, defineComponent, onMounted, reactive, ref, watch } from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';

import { Sds } from '@/interfaces/model/admin/sds';
import { NewSds } from '@/lib/constructor/model/admin/sds';
import { StatusId } from '@/lib/enum';
import { pdfDisplayOptions, statusList } from '@/lib/formItem';
import { store } from '@/store/index';
import {
  dispatchAdminDeleteSdses,
  dispatchAdminGetSds,
  dispatchAdminGetSdsPdf,
  dispatchAdminUpdateSds,
  dispatchGetAdminSdses,
} from '@/store/main/actionsAdmin';
import AdminSdsTable from '@/views/components/views/dashboard/AdminSdsTable.vue';
import BottomSheet from '@/views/components/views/dashboard/BottomSheet.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';

export interface AdminSds extends Sds {
  check: boolean;
}

export default defineComponent({
  components: {
    AdminSdsTable,
    BottomSheet,
    PdfViewer,
    SdsTableDrawer,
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
  setup() {
    const allSdsCheck = ref<boolean>(false);
    const showSdsDetailView = ref<boolean>(false);
    const selectedPdfDisplayOption = ref<string>('none');
    const pdfBlob = ref<string>('');
    const pdfName = ref<string>('');
    const sdses = ref<AdminSds[]>([]);
    const keywordList = ref<Array<string>>([]);
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const total = ref<number>(0);
    const page = ref<number>(1);
    const limit = ref<number>(50);
    const isLoadingSdses = ref<boolean>(false);
    const isLoadingSds = ref<boolean>(false);
    const statusIdList = ref<Array<number>>([...StatusId.values()]);
    const isEditing = ref<boolean>(false);
    const isLoading = ref<boolean>(false);
    const showData = ref<boolean>(false);

    watch(allSdsCheck, (next, prev) => {
      sdses.value.forEach((row) => (row.check = next));
    });

    const sdsSelectedBottomSheetCheckedSum = computed((): number => {
      return sdses.value.filter((row) => row.check === true).length;
    });

    const sds = reactive<AdminSds>({ ...NewSds, check: false });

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

    const showSdsDetail = async (item: AdminSds, index: number): Promise<void> => {
      // 一旦ビューを出す
      showSdsDetailView.value = true;
      isLoadingSds.value = true;

      await fetchSds(item.uuid);
      await fetchPdfData(item.uuid, item.company_id);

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
      await fetchPdfData(item.uuid, item.company_id);

      selectedPdfDisplayOption.value = 'max';
      showSdsDetailView.value = false;
      pdfName.value = item.name;
    };

    const pdpageScalefApp = computed((): string => {
      return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
    });

    const fetchPdfData = async (
      fileUuid: string,
      companyId: string
    ): Promise<void> => {
      const res = await dispatchAdminGetSdsPdf(store, {
        companyId: companyId,
        fileUuid: fileUuid,
      });
      if (res) {
        pdfBlob.value = `data:application/pdf;base64,${res.data.data}`;
      }
    };

    const fetchSds = async (sdsId: string): Promise<void> => {
      isLoading.value = true;

      const fileUuid = sdsId;
      const res = await dispatchAdminGetSds(store, {
        fileUuid: fileUuid,
      });
      if (res) {
        sds.id = res.data.sds.id;
        sds.uuid = res.data.sds.uuid;
        sds.name = res.data.sds.name;
        sds.note = res.data.sds.note;
        sds.company_id = res.data.sds.company_id;
        sds.status_id = res.data.sds.status_id;
        sds.updated_by = res.data.sds.updated_by;
        sds.timestamp = res.data.sds.timestamp;
        sds.published_at = res.data.sds.published_at;
        sds.revised_at = res.data.sds.revised_at;
        sds.created_at = res.data.sds.created_at;
        sds.updated_at = res.data.sds.updated_at;
        sds.deleted_at = res.data.sds.deleted_at;

        sds.sds_section8_list = res.data.sds.sds_section8_list;
        sds.sds_section14 = res.data.sds.sds_section14;
        sds.sds_products = res.data.sds.sds_products.map((x) => {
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
              skinCorrosionIrritation: x.sds_section2_ghs.skin_corrosion_irritation,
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
                concentration_inequarity_sign_min: s3.concentration_inequarity_sign_min,
                concentration_inequarity_sign_max: s3.concentration_inequarity_sign_max,
                concentration_unit: s3.concentration_unit,
                concentration_min: s3.concentration_min,
                concentration_max: s3.concentration_max,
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
                concentration_unit: section8.concentration_unit,
                amount_unit: section8.amount_unit,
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
                concentration_unit: section8.concentration_unit,
                amount_unit: section8.amount_unit,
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
                  concentration_unit: section8.concentration_unit,
                  amount_unit: section8.amount_unit,
                  other: section8.other,
                  created_at: section8.created_at,
                  updated_at: section8.updated_at,
                  deleted_at: section8.deleted_at,
                  material_list: section8.material_list.map((material) => {
                    return {
                      id: material.id,
                      sds_id: material.sds_id,
                      sds_section8_dnel_dmel_id: material.sds_section8_dnel_dmel_id,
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
                created_at: section15.created_at,
                updated_at: section15.updated_at,
                deleted_at: section15.deleted_at,
                material_list: section15.material_list.map((material) => {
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
                email: im.email,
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
                email: im.email,
                created_at: im.created_at,
                updated_at: im.updated_at,
                deleted_at: im.deleted_at,
              };
            }),
          };
        });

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
        sdses.value.splice(0);
        sdses.value.push(
          ...res.data.sdses.map((x) => {
            return { ...x, check: false };
          })
        );
        total.value = res.data.total;
      }

      isLoadingSdses.value = false;
    };

    const deleteSds = async (
      fileUuid: string,
    ): Promise<void> => {
      const res = await dispatchAdminDeleteSdses(store, {
        sds_uuid_list: [fileUuid],
      });
      if (res) {
        await fetchSdses();
      }
    };

    const deleteSdses = async (): Promise<void> => {
      const checkedFileList = sdses.value.filter((row) => row.check === true);

      const res = await dispatchAdminDeleteSdses(store, {
        sds_uuid_list: checkedFileList.map((x) => x.uuid),
      });
      if (res) {
        await fetchSdses();
      }
    };

    const updateSds = async (sdsId: string, data: AdminSds): Promise<void> => {
      const res = await dispatchAdminUpdateSds(store, {
        sdsId: sdsId,
        form: {
          name: data.name,
          note: data.note,
          status_id: data.status_id,
          published_at: data.published_at,
          revised_at: data.revised_at,
          sds_section14: {
            id: data.sds_section14.id,
            un_number: data.sds_section14.un_number,
          },
          updated_by: store.state.main.userProfile.uuid,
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
                  email: im.email,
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
                  email: im.email,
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
                substances_and_mixtures: x.sds_section2_ghs.substancesAndMixtures,
                oxidizing_liquids: x.sds_section2_ghs.oxidizingLiquids,
                oxidizing_solids: x.sds_section2_ghs.oxidizingSolids,
                organic_peroxides: x.sds_section2_ghs.organicPeroxides,
                corrosive_to_metals: x.sds_section2_ghs.corrosiveToMetals,
                desensitized_explosives: x.sds_section2_ghs.desensitizedExplosives,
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
                    text: r.text,
                    id: r.id,
                    sds_product_id: r.sds_product_id,
                    deleted_at: r.deleted_at,
                  };
                }),
              sds_section2_ghs_toxicity_single_exposures:
                x.sds_section2_ghs_toxicity_single_exposures.map((r) => {
                  return {
                    text: r.text,
                    id: r.id,
                    sds_product_id: r.sds_product_id,
                    deleted_at: r.deleted_at,
                  };
                }),
              sds_section2_ghs_toxicity_repeated_exposures:
                x.sds_section2_ghs_toxicity_repeated_exposures.map((r) => {
                  return {
                    text: r.text,
                    id: r.id,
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
                  concentration_inequarity_sign_min: s3.concentration_inequarity_sign_min,
                  concentration_inequarity_sign_max: s3.concentration_inequarity_sign_max,
                  concentration_unit: s3.concentration_unit,
                  concentration_min: s3.concentration_min,
                  concentration_max: s3.concentration_max,
                  encs_number: s3.encs_number,
                  ishl_number: s3.ishl_number,
                  deleted_at: s3.deleted_at,
                  sds_section3_cas_list: s3.sds_section3_cas_list.map((cas) => {
                    return {
                      id: cas.id,
                      sds_section3_id: cas.sds_section3_id,
                      cas_number: cas.cas_number,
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
                  concentration_unit: section8.concentration_unit,
                  amount_unit: section8.amount_unit,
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
              }),
              sds_section8_jsoh_list: x.sds_section8_jsoh_list.map((section8) => {
                return {
                  id: section8.id,
                  sds_product_id: section8.sds_product_id,
                  category_concentration: section8.category_concentration,
                  category_dust: section8.category_dust,
                  category_dust_respirable: section8.category_dust_respirable,
                  ppm: section8.ppm,
                  amount: section8.amount,
                  concentration_unit: section8.concentration_unit,
                  amount_unit: section8.amount_unit,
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
              }),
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
                    concentration_unit: section8.concentration_unit,
                    amount_unit: section8.amount_unit,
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
                          sds_section15_material_id: cas.sds_section15_material_id,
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
        await fetchSdses();
      }
    };

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = "編集中の作業は保存されませんが、よろしいですか？";
      }
    };

    onMounted(async (): Promise<void> => {
      await fetchSdses();
      window.onbeforeunload = confirmSave;
    });
    
    return {
      keywordList,
      statusIdList,
      statusList,
      productFormItems,
      sds,
      page,
      limit,
      total,
      sdses,
      pdfBlob,
      pdfName,
      pdpageScalefApp,
      showData,
      hasNextSds,
      hasPrevSds,
      showSdsDetailView,
      sdsSelectedBottomSheetCheckedSum,
      isLoading,
      isLoadingSds,
      isLoadingSdses,
      isEditing,
      selectedPdfDisplayOption,
      allSdsCheck,
      pdfDisplayOptions,
      showSdsDetail,
      showNextSds,
      showPdf,
      showPrevSds,
      resetPagenation,
      resetSearchForm,
      fetchSdses,
      deleteSds,
      fetchSds,
      deleteSdses,
      updateSds,
    }
  },
});
</script>
