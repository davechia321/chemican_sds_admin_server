<template>
  <div>
    <v-main class="d-flex flex-row fill-height">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row fill-height">
          <AdminFileUpload
            :files.sync="files"
            :fileUuid="props.fileUuid"
            :sds="sds"
            :uploadAreaShow="uploadAreaShow"
            :isUploading="isUploading"
            @uploadAreaShowToggle="uploadAreaShowToggle"
            @postExcel="updateAdminFileByExcel"
            @updateSection8="updateAdminSdsSection8ByExcel"
            @downloadSds="downloadSds"
          />
        </div>
        <v-btn
          @click="showData = true"
          :loading="isLoading"
          :disabled="isLoading"
        >
          データを表示する(編集機能は使わないでください)
        </v-btn>
      </div>
    </v-main>
    <SdsTableDrawer
      v-if="showData"
      width="100%"
      :isValid.sync="isValid"
      :isLoadingSds="isLoading"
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
    <v-alert
      class="mt-2"
      v-model="hasError"
      type="error"
      border="left"
      dismissible
      colored-border
    >
      <p class="my-0">[message]</p>
      <div>
        {{ error.message }}
      </div>
      <p class="my-0">[filename_and_date]</p>
      <div v-for="(value, key) in error.filename_and_date">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_1]</p>
      <div v-for="(value, key) in error.section_1">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_2]</p>
      <div v-for="(value, key) in error.section_2">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_3]</p>
      <div v-for="(value, key) in error.section_3">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_8]</p>
      <div v-for="(value, key) in error.section_8">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_8_acgih]</p>
      <div v-for="(value, key) in error.sds_section_8_acgih">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_8_jsoh]</p>
      <div v-for="(value, key) in error.sds_section_8_jsoh">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_8_dnel]</p>
      <div v-for="(value, key) in error.sds_section_8_dnel_dmel">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_8_skin_protection]</p>
      <div v-for="(value, key) in error.sds_section_8_skin_protection">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_9]</p>
      <div v-for="(value, key) in error.section_9">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
      <br />
      <p class="my-0">[section_14]</p>
      <div v-for="(value, key) in error.section_14">
        行番号: {{ key }}<br />
        <p v-for="(value, key) in value" class="my-0">
          {{ key }}: {{ value.error_message }}(入力した値: {{ value.value }})
        </p>
      </div>
    </v-alert>
  </div>
</template>

<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import { Sds } from '@/interfaces/model/admin/sds';
import { NewSds } from '@/lib/constructor/model/admin/sds';
import { adminStatusList } from '@/lib/formItem';
import router from '@/router';
import { store } from '@/store/index';
import {
  dispatchAdminGetSds,
  dispatchAdminGetSdsPdf,
  dispatchAdminUpdateSds,
  dispatchAdminUpdateSdsByExcel,
  dispatchAdminUpdateSdsSection8,
} from '@/store/main/actionsAdmin';
import AdminFileUpload from '@/views/components/views/dashboard/AdminFileUpload.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';

export interface AdminSds extends Sds {
  check: boolean;
}

const sds = ref<AdminSds>({ ...NewSds, check: false });
const uploadAreaShow = ref<boolean>(false);
const files = ref<Array<File>>([]);
const productFormItems = ref<Array<{ text: string; value: number }>>([]);
const materialFormItems = ref<Array<FormItem>>([]);
const casFormItems = ref<Array<FormItem>>([]);
const isUploading = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const isValid = ref<boolean>(false);
const showData = ref<boolean>(false);
const hasError = ref<boolean>(false);
const pdfBlob = ref<string>('');
const error = reactive<{
  message: Object;
  filename_and_date: Object;
  section_1: Object;
  section_2: Object;
  section_3: Object;
  section_8: Object;
  sds_section_8_acgih: Object;
  sds_section_8_jsoh: Object;
  sds_section_8_dnel_dmel: Object;
  sds_section_8_skin_protection: Object;
  section_9: Object;
  section_14: Object;
}>({
  message: {},
  filename_and_date: {},
  section_1: {},
  section_2: {},
  section_3: {},
  section_8: {},
  sds_section_8_acgih: {},
  sds_section_8_jsoh: {},
  sds_section_8_dnel_dmel: {},
  sds_section_8_skin_protection: {},
  section_9: {},
  section_14: {},
});

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

const uploadAreaShowToggle = (): void => {
  uploadAreaShow.value = !uploadAreaShow.value;
};

const fetchAdminSds = async (): Promise<void> => {
  isLoading.value = true;

  const fileUuid = props.fileUuid;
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
    sds.value.assistant_logs = res.data.sds.assistant_logs;
    sds.value.created_at = res.data.sds.created_at;
    sds.value.updated_at = res.data.sds.updated_at;
    sds.value.deleted_at = res.data.sds.deleted_at;

    sds.value.sds_section14 = res.data.sds.sds_section14;
    sds.value.sds_section8_list = res.data.sds.sds_section8_list;
    sds.value.sds_products = res.data.sds.sds_products.map((x) => {
      return {
        name: x.name,
        sds_section2_ghs: {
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
        },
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
        sds_section2_ghs_reproductive_toxicities:
          x.sds_section2_ghs_reproductive_toxicities.map((r) => {
            return {
              text: r.text,
              id: r.id,
              sds_id: r.sds_id,
              sds_product_id: r.sds_product_id,
            };
          }),
        sds_section2_ghs_toxicity_single_exposures:
          x.sds_section2_ghs_toxicity_single_exposures.map((r) => {
            return {
              text: r.text,
              id: r.id,
              sds_id: r.sds_id,
              sds_product_id: r.sds_product_id,
            };
          }),
        sds_section2_ghs_toxicity_repeated_exposures:
          x.sds_section2_ghs_toxicity_repeated_exposures.map((r) => {
            return {
              text: r.text,
              id: r.id,
              sds_id: r.sds_id,
              sds_product_id: r.sds_product_id,
            };
          }),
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
        sds_section1_importers: x.sds_section1_importers.map((im) => {
          return {
            name: im.name,
            phone: im.phone,
            address: im.address,
          };
        }),
        sds_section1_manufacturers: x.sds_section1_manufacturers.map((im) => {
          return {
            name: im.name,
            phone: im.phone,
            address: im.address,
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

const updateAdminFileByExcel = async (): Promise<void> => {
  if (!files.value.length) {
    return;
  }

  isUploading.value = true;

  const payload = {
    fileUuid: props.fileUuid,
    form: {
      file: files.value[0],
      status_id: sds.value.status_id,
      assistant_log_id: sds.value.assistant_logs[0].id,
    },
  };
  const res = await dispatchAdminUpdateSdsByExcel(store, payload);
  if (res?.status == 200) {
    router.push({ name: 'adminSdsCompleted' });
  }
  if (res.status == 400 && res.data) {
    hasError.value = true;
    error.message = res.data.message;
    error.filename_and_date = res.data.filename_and_date;
    error.section_1 = res.data.section_1;
    error.section_2 = res.data.section_2;
    error.section_3 = res.data.section_3;
    error.section_8 = res.data.section_8;
    error.sds_section_8_acgih = res.data.sds_section_8_acgih;
    error.sds_section_8_jsoh = res.data.sds_section_8_jsoh;
    error.sds_section_8_dnel_dmel = res.data.sds_section_8_dnel_dmel;
    error.sds_section_8_skin_protection =
      res.data.sds_section_8_skin_protection;
    error.section_9 = res.data.section_9;
    error.section_14 = res.data.section_14;
    updateFiles([]);
  }

  isUploading.value = false;
};

const updateAdminSdsSection8ByExcel = async (): Promise<void> => {
  if (!files.value.length) {
    return;
  }

  isUploading.value = true;

  const payload = {
    sdsId: props.fileUuid,
    form: {
      file: files.value[0],
    },
  };
  const res = await dispatchAdminUpdateSdsSection8(store, payload);
  if (res?.status == 200) {
    router.push({ name: 'adminSdsCompleted' });
  }
  if (res.status == 400 && res.data) {
    hasError.value = true;
    error.message = res.data.message;
    error.filename_and_date = res.data.filename_and_date;
    error.section_1 = res.data.section_1;
    error.section_2 = res.data.section_2;
    error.section_3 = res.data.section_3;
    error.section_8 = res.data.section_8;
    error.sds_section_8_acgih = res.data.sds_section_8_acgih;
    error.sds_section_8_jsoh = res.data.sds_section_8_jsoh;
    error.sds_section_8_dnel_dmel = res.data.sds_section_8_dnel_dmel;
    error.sds_section_8_skin_protection =
      res.data.sds_section_8_skin_protection;
    error.section_9 = res.data.section_9;
    error.section_14 = res.data.section_14;
    console.log(error);
    updateFiles([]);
  }

  isUploading.value = false;
};

const updateFiles = (e: any): void => {
  files.value.splice(0);
  files.value.push(...e);
};

const updateSds = async (sdsId: string, data: AdminSds): Promise<void> => {
  isLoading.value = true;

  const res = await dispatchAdminUpdateSds(store, {
    sdsId: sdsId,
    form: {
      name: data.name,
      note: data.note,
      status_id: data.status_id,
      published_at: data.published_at,
      revised_at: data.revised_at,
      un_number: data.sds_section14.un_number,
      sds_section8_list: data.sds_section8_list.map((section8) => {
        return section8.skin_protection;
      }),
      products: data.sds_products.map((x) => {
        return {
          name: x.name,
          sds_section2_ghs: {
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
          },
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
          sds_section2_ghs_reproductive_toxicities:
            x.sds_section2_ghs_reproductive_toxicities.map((r) => {
              return {
                text: r.text,
              };
            }),
          sds_section2_ghs_toxicity_single_exposures:
            x.sds_section2_ghs_toxicity_single_exposures.map((r) => {
              return {
                text: r.text,
              };
            }),
          sds_section2_ghs_toxicity_repeated_exposures:
            x.sds_section2_ghs_toxicity_repeated_exposures.map((r) => {
              return {
                text: r.text,
              };
            }),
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
          sds_section15_list: x.sds_section15_list.map((section15) => {
            return {
              law: section15.law,
              regulation1: section15.regulation1,
              regulation2: section15.regulation2,
              regulation3: section15.regulation3,
              regulation4: section15.regulation4,
              regulation5: section15.regulation5,
              applicable: section15.applicable,
              material_list: section15.material_list.map((material) => {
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
  isLoading.value = false;

  if (res) {
    fetchAdminSds();
  }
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

onMounted(async (): Promise<void> => {
  await fetchAdminSds();
});
</script>
