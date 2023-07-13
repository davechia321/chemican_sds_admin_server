<template>
  <div>
    <v-main class="d-flex flex-row fill-height">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row fill-height">
          <AdminCrossCheckDetailInfo
            :sds="sds"
            :isUpdating="isUpdating"
            :crossCheckComments="crossCheckComments"
            @downloadSds="downloadSds"
          />
        </div>
        <v-btn
          class="my-2"
          @click="showData = true"
          :loading="isLoading"
          :disabled="isLoading"
          outlined
          color="primary"
        >
          データを表示する(管理者以外ステータスの更新はできません)
        </v-btn>
        <v-dialog v-model="toAssistantDoneDialog" width="500" :retain-focus="false">
          <template v-slot:activator="dialogActivator">
            <v-btn
              class="my-2"
              outlined
              @click="openToAssistantDoneDialog"
              :isLoading="isLoading"
              color="error"
            >
              ダブルチェック前に戻す
            </v-btn>
          </template>

          <v-card>
            <v-card-title class="text-h5 lighten-2">
              ダブルチェック前に戻しますか？
            </v-card-title>
            <v-card-text>
              「ダブルチェック前に戻す」をクリックすると、ステータスが「ダブルチェック前SDS」に戻ります。
            </v-card-text>

            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn color="cancel" text @click="closeToAssistantDoneDialog">
                キャンセル
              </v-btn>
              <v-btn
                color="error"
                text
                @click="updateSdsToAssistantDone(), closeToAssistantDoneDialog()"
              >
                ダブルチェック前に戻す
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
        <v-dialog v-model="toAssistantCheckingDialog" width="500" :retain-focus="false">
          <template v-slot:activator="dialogActivator">
            <BaseButtonSubmit
              class="px-2 mb-2 error"
              text="再入力を依頼する"
              @click="openToAssistantCheckingDialog"
              :isLoading="isLoading"
            />
          </template>

          <v-card>
            <v-card-title class="text-h5 lighten-2">
              再入力を依頼しますか？
            </v-card-title>
            <v-card-text>
              「再入力を依頼する」をクリックすると、ステータスが「作業中SDS」に戻ります。
            </v-card-text>
            <v-card-text>
            <v-form v-model="isValidForm" ref="form">
              <v-textarea
                v-model="comment"
                label="コメント"
                placeholder="コメントを入力してください"
                rows="2"
                variant="outlined"
                :rules="[rules.required]"
              ></v-textarea>
            </v-form>
               <p class="mt-5">
               ※再入力を依頼をする場合は、必ずコメントを入力してください。
               </p>
            </v-card-text>

            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn color="cancel" text @click="closeToAssistantCheckingDialog">
                キャンセル
              </v-btn>
              <v-btn
                color="error"
                text
                :disabled="!isValidForm"
                @click="updateSdsToAssistantChecking(), closeToAssistantCheckingDialog()"
              >
                再入力を依頼する
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
        <v-dialog v-model="finishCrossCheckingDialog" width="500" :retain-focus="false">
          <template v-slot:activator="dialogActivator">
            <BaseButtonSubmit
              class="px-2 mb-2"
              text="ダブルチェックを完了する"
              @click="openFinishCrossCheckingDialog"
              :isLoading="isLoading"
              :disabled="!isValid"
            />
          </template>

          <v-card>
            <v-card-title class="text-h5 lighten-2">
              ダブルチェックの結果を入力してください
            </v-card-title>
            <v-card-text>
              「完了する」をクリックすると、ダブルチェックの完了日時がログに記録されます。
            </v-card-text>

            <v-divider></v-divider>

            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn color="cancel" text @click="closeFinishCrossCheckingDialog">
                キャンセル
              </v-btn>
              <v-btn
                color="primary"
                text
                @click="updateCrossCheckLog(), closeFinishCrossCheckingDialog()"
              >
                完了する
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
      </div>
    </v-main>
    <SdsTableDrawer
      v-if="showData"
      :isEditing.sync="isEditing"
      :isValid.sync="isValid"
      :isLoadingSds="isLoading"
      :uuid="sds.uuid"
      :statusList="adminStatusList"
      :productFormItems.sync="productFormItems"
      :materialFormItems.sync="materialFormItems"
      :casFormItems.sync="casFormItems"
      :showSdsDetailView.sync="showData"
      :pdf="pdfBlob"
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
      @updateCompanySds="updateSds(sds.uuid, sds)"
      @cancelEdit="fetchAdminSds"
    />
  </div>
</template>

<script lang="ts">
import { defineComponent, onMounted, ref } from 'vue';
import { NavigationGuardNext, Route } from 'vue-router';

import { FormItem } from '@/interfaces/lib/model';
import { Sds } from '@/interfaces/model/admin/sds';
import { NewSds } from '@/lib/constructor/model/admin/sds';
import { adminStatusList } from '@/lib/formItem';
import { store } from '@/store/index';
import {
  dispatchAdminGetSds,
  dispatchAdminGetSdsPdf,
  dispatchAdminUpdateSds,
  dispatchUpdateAdminSdsCrossCheckingEnd,
  dispatchUpdateAdminSdsCrossCheckingToAssistantDone,
  dispatchUpdateAdminSdsCrossCheckingToAssistantChecking,
  dispatchAdminGetSdsCrossCheckComments,
} from '@/store/main/actionsAdmin';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import AdminCrossCheckDetailInfo from '@/views/components/views/dashboard/AdminCrossCheckDetailInfo.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';
import { required } from '@/lib/rule';
import router from '@/router';

export interface AdminSds extends Sds {
  check: boolean;
}

export default defineComponent({
  components: {
    BaseButtonSubmit,
    AdminCrossCheckDetailInfo,
    SdsTableDrawer,
  },
  props: {
    sdsId: {
      type: String,
      default: '',
    },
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
    const sds = ref<AdminSds>({ ...NewSds, check: false });
    const productFormItems = ref<Array<{ text: string; value: number }>>([]);
    const materialFormItems = ref<Array<FormItem>>([]);
    const casFormItems = ref<Array<FormItem>>([]);
    const isUpdating = ref<boolean>(false);
    const isLoading = ref<boolean>(false);
    const isValid = ref<boolean>(false);
    const isEditing = ref<boolean>(false);
    const showData = ref<boolean>(false);
    const pdfBlob = ref<string>('');
    const toAssistantDoneDialog = ref<boolean>(false);
    const toAssistantCheckingDialog = ref<boolean>(false);
    const finishCrossCheckingDialog = ref<boolean>(false);
    const isValidForm = ref<boolean>(false);
    const rules = { required: required };
    const comment = ref<string>('');
    const crossCheckComments = ref<any[]>([]);

    const openToAssistantDoneDialog = (): void => {
      toAssistantDoneDialog.value = true;
    };

    const openToAssistantCheckingDialog = (): void => {
      toAssistantCheckingDialog.value = true;
    };

    const openFinishCrossCheckingDialog = (): void => {
      finishCrossCheckingDialog.value = true;
    };

    const closeToAssistantDoneDialog = (): void => {
      toAssistantDoneDialog.value = false;
    };

    const closeToAssistantCheckingDialog = (): void => {
      toAssistantCheckingDialog.value = false;
    };

    const closeFinishCrossCheckingDialog = (): void => {
      finishCrossCheckingDialog.value = false;
    };

    const fetchAdminSds = async (): Promise<void> => {
      isLoading.value = true;

      const fileUuid = props.sdsId;
      const res = await dispatchAdminGetSds(store, {
        fileUuid: fileUuid,
      });

      if (res) {
        sds.value.uuid = res.data.sds.uuid;
        sds.value.id = res.data.sds.id;
        sds.value.name = res.data.sds.name;
        sds.value.note = res.data.sds.note;
        sds.value.company_id = res.data.sds.company_id;
        sds.value.status_id = res.data.sds.status_id;
        sds.value.updated_by = res.data.sds.updated_by;
        sds.value.timestamp = res.data.sds.timestamp;
        sds.value.published_at = res.data.sds.published_at;
        sds.value.revised_at = res.data.sds.revised_at;
        sds.value.created_at = res.data.sds.created_at;
        sds.value.updated_at = res.data.sds.updated_at;
        sds.value.deleted_at = res.data.sds.deleted_at;

        sds.value.sds_section14 = res.data.sds.sds_section14;
        sds.value.sds_products = res.data.sds.sds_products.map((x) => {
          return {
            id: x.id,
            sds_id: x.sds_id,
            name: x.name,
            created_at: x.created_at,
            updated_at: x.updated_at,
            deleted_at: x.deleted_at,
            sds_section1_importers: x.sds_section1_importers.map((im) => {
              return {
                id: im.id,
                sds_id: im.sds_id,
                sds_product_id: im.sds_product_id,
                name: im.name,
                phone: im.phone,
                email: im.email,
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
                email: im.email,
                created_at: im.created_at,
                updated_at: im.updated_at,
                deleted_at: im.deleted_at,
              };
            }),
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
              created_at: x.sds_section2_ghs.created_at,
              updated_at: x.sds_section2_ghs.updated_at,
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
                other: section8.other,
                concentration_unit: section8.concentration_unit,
                amount_unit: section8.amount_unit,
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
          };
        });
        sds.value.assistant_log_cross_checks =
          res.data.sds.assistant_log_cross_checks;
        sds.value.sds_section8_list = res.data.sds.sds_section8_list;

        productFormItems.value.splice(0);
        productFormItems.value.push(
          ...res.data.sds.sds_products.map((x, idx) => {
            return {
              text: x.name,
              value: idx,
            };
          })
        );
        materialFormItems.value.splice(0);
        casFormItems.value.splice(0);
        for (const product of res.data.sds.sds_products) {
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
      }

      isLoading.value = false;
    };

    const fetchSdsCrossCheckComments = async (sdsUuid: string): Promise<void> => {
      crossCheckComments.value = [];
      const res = await dispatchAdminGetSdsCrossCheckComments(store, {
        sdsUuid: sdsUuid,
      });
      if (res) {
        crossCheckComments.value = res.data;
      }
    };

    const resetCrossCheckComments = (): void => {
      crossCheckComments.value = [];
    };

    const downloadSds = async (
      sdsId: string,
      companyId: string,
      fileName: string
    ): Promise<void> => {
      const res = await dispatchAdminGetSdsPdf(store, {
        companyId: companyId,
        fileUuid: sdsId,
      });
      if (res) {
        let element = document.createElement('a');
        // @ts-ignore
        element.href = `data:application/pdf;base64,${res.data.data}`;
        element.download = fileName;
        element.target = '_blank';
        element.click();
      }
    };

    const updateSds = async (sdsId: string, data: Sds): Promise<void> => {
      isLoading.value = true;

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
      isLoading.value = false;

      if (res) {
        fetchAdminSds();
      }
    };

    const updateCrossCheckLog = async (): Promise<void> => {
      isLoading.value = true;

      await dispatchUpdateAdminSdsCrossCheckingEnd(store, {
        assistantLogCrossCheckId: sds.value.assistant_log_cross_checks[0].id,
      });

      isLoading.value = false;
    };

    const updateSdsToAssistantDone = async (): Promise<void> => {
      isLoading.value = true;

      await dispatchUpdateAdminSdsCrossCheckingToAssistantDone(store, {
        assistantLogCrossCheckId: sds.value.assistant_log_cross_checks[0].id,
        userId: store.state.main.userProfile.uuid,
        sdsId: sds.value.uuid,
        comment: comment.value,
      });

      isLoading.value = false;
      router.push({ name: 'adminSdsCrossCheckProcessing' });
    };

    const updateSdsToAssistantChecking = async (): Promise<void> => {
      isLoading.value = true;

      await dispatchUpdateAdminSdsCrossCheckingToAssistantChecking(store, {
        assistantLogCrossCheckId: sds.value.assistant_log_cross_checks[0].id,
        userId: store.state.main.userProfile.uuid,
        sdsId: sds.value.uuid,
        comment: comment.value,
      });

      isLoading.value = false;
      router.push({ name: 'adminSdsCrossCheckProcessing' });
    };

    const confirmSave = (event): void => {
      if (isEditing.value) {
        event.preventDefault();
        event.returnValue = "編集中の作業は保存されませんが、よろしいですか？";
      }
    };

    onMounted(async (): Promise<void> => {
      await fetchAdminSds();
      await fetchSdsCrossCheckComments(sds.value.uuid);
      window.onbeforeunload = confirmSave;
    });

    return {
      adminStatusList,
      isLoading,
      isUpdating,
      isValid,
      isEditing,
      showData,
      toAssistantDoneDialog,
      toAssistantCheckingDialog,
      finishCrossCheckingDialog,
      isValidForm,
      rules,
      comment,
      pdfBlob,
      sds,
      crossCheckComments,
      productFormItems,
      materialFormItems,
      casFormItems,
      openFinishCrossCheckingDialog,
      openToAssistantCheckingDialog,
      openToAssistantDoneDialog,
      closeFinishCrossCheckingDialog,
      closeToAssistantCheckingDialog,
      closeToAssistantDoneDialog,
      fetchAdminSds,
      downloadSds,
      updateSds,
      updateSdsToAssistantDone,
      updateSdsToAssistantChecking,
      updateCrossCheckLog,
    };
  },
});
</script>
