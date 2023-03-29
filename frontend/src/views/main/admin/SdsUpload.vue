<template>
  <div>
    <v-main class="d-flex flex-row fill-height">
      <div
        class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
      >
        <div class="d-flex flex-row fill-height">
          <AdminFileUpload
            :files.sync="files"
            :companyFile="sds"
            :isUploading="isUploading"
            @postExcel="updateAdminFileByExcel"
            @updateFiles="updateFiles"
            @downloadSds="downloadSds"
            @updateSection8="updateAdminSdsSection8ByExcel"
          />
        </div>
        <v-btn
          @click="showData = true"
          :loading="isLoading"
          :disabled="isLoading"
        >
          データを表示する(削除機能は使わないでください)
        </v-btn>
        <v-dialog v-model="dialog" width="500" :retain-focus="false">
          <template v-slot:activator="dialogActivator">
            <BaseButtonSubmit
              class="px-2 my-2"
              text="一次入力を完了する"
              @click="openDialog"
              :isLoading="isLoading"
              :disabled="!isValid"
            />
          </template>

          <v-card>
            <v-card-title class="text-h5 lighten-2">
              作業を完了しますか？
            </v-card-title>
            <v-card-text>
              「完了する」をクリックすると、完了日時がログに記録されます。
            </v-card-text>

            <v-divider></v-divider>

            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn color="cancel" text @click="closeDialog">
                キャンセル
              </v-btn>
              <v-btn
                color="primary"
                text
                @click="updateStatusId(), closeDialog()"
              >
                完了する
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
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
              {{ key }}: {{ value.error_message }}(入力した値:
              {{ value.value }})
            </p>
          </div>
          <br />
          <p class="my-0">[section_1]</p>
          <div v-for="(value, key) in error.section_1">
            行番号: {{ key }}<br />
            <p v-for="(value, key) in value" class="my-0">
              {{ key }}: {{ value.error_message }}(入力した値:
              {{ value.value }})
            </p>
          </div>
          <br />
          <p class="my-0">[section_2]</p>
          <div v-for="(value, key) in error.section_2">
            行番号: {{ key }}<br />
            <p v-for="(value, key) in value" class="my-0">
              {{ key }}: {{ value.error_message }}(入力した値:
              {{ value.value }})
            </p>
          </div>
          <br />
          <p class="my-0">[section_3]</p>
          <div v-for="(value, key) in error.section_3">
            行番号: {{ key }}<br />
            <p v-for="(value, key) in value" class="my-0">
              {{ key }}: {{ value.error_message }}(入力した値:
              {{ value.value }})
            </p>
          </div>
          <br />
          <p class="my-0">[section_8]</p>
          <div v-for="(value, key) in error.section_8">
            行番号: {{ key }}<br />
            <p v-for="(value, key) in value" class="my-0">
              {{ key }}: {{ value.error_message }}(入力した値:
              {{ value.value }})
            </p>
          </div>
          <br />
          <p class="my-0">[section_9]</p>
          <div v-for="(value, key) in error.section_9">
            行番号: {{ key }}<br />
            <p v-for="(value, key) in value" class="my-0">
              {{ key }}: {{ value.error_message }}(入力した値:
              {{ value.value }})
            </p>
          </div>
          <br />
          <p class="my-0">[section_14]</p>
          <div v-for="(value, key) in error.section_14">
            行番号: {{ key }}<br />
            <p v-for="(value, key) in value" class="my-0">
              {{ key }}: {{ value.error_message }}(入力した値:
              {{ value.value }})
            </p>
          </div>
        </v-alert>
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
      @updateCompanySds="updateSds(sds.uuid, sds)"
    />
  </div>
</template>

<script setup lang="ts">
import { onMounted, reactive, ref } from 'vue';

import { StatusId } from '@/lib/enum';
import router from '@/router';
import { store } from '@/store/index';
import { adminStatusList } from '@/lib/formItem';
import { FormItem } from '@/interfaces/lib/model';
import {
  dispatchAdminGetCompanySds,
  dispatchAdminGetCompanySdsData,
  dispatchAdminUpdateSds,
  dispatchAdminUpdateCompanySds,
  dispatchAdminUpdateCompanySdsStatusId,
  dispatchUpdateAdminSdsWorkingEnd,
  dispatchAdminUpdateSdsSection8,
} from '@/store/main/actionsAdmin';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import AdminFileUpload from '@/views/components/views/dashboard/AdminFileUpload.vue';
import { CompanySds } from '@/views/components/views/dashboard/CompanySdsTable.vue';
import SdsTableDrawer from '@/views/components/views/dashboard/SdsTableDrawer.vue';

const sds = ref<CompanySds>({
  id: 0,
  uuid: '',
  name: '',
  note: '',
  company_id: '',
  company_name: '',
  status_id: 0,
  updated_by: '',
  timestamp: 0,
  published_at: null,
  revised_at: null,
  created_at: '',
  updated_at: '',
  deleted_at: '',
  assistant_logs: [],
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

const productFormItems = ref<Array<{ text: string; value: number }>>([]);
const materialFormItems = ref<Array<FormItem>>([]);
const casFormItems = ref<Array<FormItem>>([]);
const files = ref<Array<File>>([]);
const isLoading = ref<boolean>(false);
const showData = ref<boolean>(false);
const pdfBlob = ref<string>('');
const isUploading = ref<boolean>(false);
const hasError = ref<boolean>(false);
const dialog = ref<boolean>(false);
const isValid = ref<boolean>(false);
const error = reactive<Object>({
  message: {},
  filename_and_date: {},
  section_1: {},
  section_2: {},
  section_3: {},
  section_9: {},
  section_14: {},
});

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

const fetchAdminCompanySds = async (): Promise<void> => {
  isLoading.value = true;

  const fileUuid = props.fileUuid;
  const res = await dispatchAdminGetCompanySds(store, {
    fileUuid: fileUuid,
  });
  if (res) {
    sds.value.uuid = res.data.sds.uuid;
    sds.value.id = res.data.sds.id;
    sds.value.name = res.data.sds.name;
    sds.value.note = res.data.sds.note;
    sds.value.company_id = res.data.sds.company_id;
    sds.value.company_name = res.data.sds.company_name;
    sds.value.status_id = res.data.sds.status_id;
    sds.value.updated_by = res.data.sds.updated_by;
    sds.value.timestamp = res.data.sds.timestamp;
    sds.value.published_at = res.data.sds.published_at;
    sds.value.revised_at = res.data.sds.revised_at;
    sds.value.assistant_logs = res.data.sds.assistant_logs;
    sds.value.created_at = res.data.sds.created_at;
    sds.value.updated_at = res.data.sds.updated_at;
    sds.value.deleted_at = res.data.sds.deleted_at;

    sds.value.sds_section2_label = res.data.sds.sds_section2_label;

    sds.value.sds_section2_ghs.explosives =
      res.data.sds.sds_section2_ghs.explosives;
    sds.value.sds_section2_ghs.flammableGases =
      res.data.sds.sds_section2_ghs.flammable_gases;
    sds.value.sds_section2_ghs.aerosols =
      res.data.sds.sds_section2_ghs.aerosols;
    sds.value.sds_section2_ghs.oxidizingGases =
      res.data.sds.sds_section2_ghs.oxidizing_gases;
    sds.value.sds_section2_ghs.gasesUnderPressure =
      res.data.sds.sds_section2_ghs.gases_under_pressure;
    sds.value.sds_section2_ghs.flammableLiquids =
      res.data.sds.sds_section2_ghs.flammable_liquids;
    sds.value.sds_section2_ghs.flammableSolids =
      res.data.sds.sds_section2_ghs.flammable_solids;
    sds.value.sds_section2_ghs.selfReactive =
      res.data.sds.sds_section2_ghs.self_reactive;
    sds.value.sds_section2_ghs.pyrophoricLiquids =
      res.data.sds.sds_section2_ghs.pyrophoric_liquids;
    sds.value.sds_section2_ghs.pyrophoricSolids =
      res.data.sds.sds_section2_ghs.pyrophoric_solids;
    sds.value.sds_section2_ghs.selfHeating =
      res.data.sds.sds_section2_ghs.self_heating;
    sds.value.sds_section2_ghs.substancesAndMixtures =
      res.data.sds.sds_section2_ghs.substances_and_mixtures;
    sds.value.sds_section2_ghs.oxidizingLiquids =
      res.data.sds.sds_section2_ghs.oxidizing_liquids;
    sds.value.sds_section2_ghs.oxidizingSolids =
      res.data.sds.sds_section2_ghs.oxidizing_solids;
    sds.value.sds_section2_ghs.organicPeroxides =
      res.data.sds.sds_section2_ghs.organic_peroxides;
    sds.value.sds_section2_ghs.corrosiveToMetals =
      res.data.sds.sds_section2_ghs.corrosive_to_metals;
    sds.value.sds_section2_ghs.desensitizedExplosives =
      res.data.sds.sds_section2_ghs.desensitized_explosives;
    sds.value.sds_section2_ghs.acuteToxicityOral =
      res.data.sds.sds_section2_ghs.acute_toxicity_oral;
    sds.value.sds_section2_ghs.acuteToxicityDermal =
      res.data.sds.sds_section2_ghs.acute_toxicity_dermal;
    sds.value.sds_section2_ghs.acuteToxicityInhalationGases =
      res.data.sds.sds_section2_ghs.acute_toxicity_inhalation_gases;
    sds.value.sds_section2_ghs.acuteToxicityInhalationVapours =
      res.data.sds.sds_section2_ghs.acute_toxicity_inhalation_vapours;
    sds.value.sds_section2_ghs.acuteToxicityInhalationDusts =
      res.data.sds.sds_section2_ghs.acute_toxicity_inhalation_dusts;
    sds.value.sds_section2_ghs.acuteToxicityInhalationMists =
      res.data.sds.sds_section2_ghs.acute_toxicity_inhalation_mists;
    sds.value.sds_section2_ghs.skinCorrosionIrritation =
      res.data.sds.sds_section2_ghs.skin_corrosion_irritation;
    sds.value.sds_section2_ghs.seriousEyeDamageIrritation =
      res.data.sds.sds_section2_ghs.serious_eye_damage_irritation;
    sds.value.sds_section2_ghs.respiratorySensitization =
      res.data.sds.sds_section2_ghs.respiratory_sensitization;
    sds.value.sds_section2_ghs.skinSensitization =
      res.data.sds.sds_section2_ghs.skin_sensitization;
    sds.value.sds_section2_ghs.germCellMutagenicity =
      res.data.sds.sds_section2_ghs.germ_cell_mutagenicity;
    sds.value.sds_section2_ghs.carcinogenicity =
      res.data.sds.sds_section2_ghs.carcinogenicity;
    sds.value.sds_section2_ghs.aspirationHazard =
      res.data.sds.sds_section2_ghs.aspiration_hazard;
    sds.value.sds_section2_ghs.hazardousToTheAquaticEnvironmentAcute =
      res.data.sds.sds_section2_ghs.hazardous_to_the_aquatic_environment_acute;
    sds.value.sds_section2_ghs.hazardousToTheAquaticEnvironmentLongTerm =
      res.data.sds.sds_section2_ghs.hazardous_to_the_aquatic_environment_long_term;
    sds.value.sds_section2_ghs.hazardousToTheOzoneLayer =
      res.data.sds.sds_section2_ghs.hazardous_to_the_ozone_layer;
    sds.value.sds_section2_ghs_reproductive_toxicities =
      res.data.sds.sds_section2_ghs_reproductive_toxicities;
    sds.value.sds_section2_ghs_toxicity_single_exposures =
      res.data.sds.sds_section2_ghs_toxicity_single_exposures;
    sds.value.sds_section2_ghs_toxicity_repeated_exposures =
      res.data.sds.sds_section2_ghs_toxicity_repeated_exposures;

    sds.value.sds_section14 = res.data.sds.sds_section14;
    sds.value.sds_section8_list = res.data.sds.sds_section8_list;
    sds.value.sds_products = res.data.sds.sds_products;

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

const openDialog = (): void => {
  dialog.value = true;
};

const closeDialog = (): void => {
  dialog.value = false;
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
      status_id: StatusId.ASSISTANT_DONE.value,
      assistant_log_id: sds.value.assistant_logs[0].id,
    },
  };
  const res = await dispatchAdminUpdateCompanySds(store, payload);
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
    error.section_9 = res.data.section_9;
    error.section_8 = res.data.section_8;
    error.section_14 = res.data.section_14;
    updateFiles([]);
  }

  isUploading.value = false;
};

const updateFiles = (e: any): void => {
  files.value.splice(0);
  files.value.push(...e);
};

const downloadSds = async (
  sdsId: string,
  companyId: string,
  fileName: string
): Promise<void> => {
  const res = await dispatchAdminGetCompanySdsData(store, {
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

const updateSds = async (sdsId: string, data: CompanySds): Promise<void> => {
  isLoading.value = true;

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
      sds_section8_list: data.sds_section8_list.map((section8) => {
        return section8.skin_protection;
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
  isLoading.value = false;

  if (res) {
    fetchAdminCompanySds();
  }
};

const updateStatusId = async (): Promise<void> => {
  isLoading.value = true;
  const payload = {
    fileUuid: props.fileUuid,
    statusId: StatusId.ASSISTANT_DONE.value,
    message: '',
  };

  const res = await dispatchAdminUpdateCompanySdsStatusId(store, payload);
  if (res.status === 200) {
    await dispatchUpdateAdminSdsWorkingEnd(store, {
      assistantLogId: sds.value.assistant_logs[0].id,
    });
  }

  isLoading.value = false;

  await fetchAdminCompanySds();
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

onMounted(async (): Promise<void> => {
  await fetchAdminCompanySds();
});
</script>
