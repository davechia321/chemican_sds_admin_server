<template>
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
          @downloadSds="downloadSds"
        />
      </div>
      <v-btn
        @click="showData = true"
        :loading="isLoading"
        :disabled="isLoading"
      >
        データを表示する(削除・編集機能は使わないでください)
      </v-btn>

      <SdsTableDrawer
        v-if="showData"
        :productFormItems="productFormItems"
        :showSdsDetailView.sync="showData"
        :pdf="pdfBlob"
        :statusId.sync="sds.status_id"
        :publishedAt.sync="sds.published_at"
        :revisedAt.sync="sds.revised_at"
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
        :desensitizedExplosives.sync="
          sds.sds_section2_ghs.desensitizedExplosives
        "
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
        :unNumber.sync="sds.sds_section14.un_number"
      />
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';

import { StatusId } from '@/lib/enum';
import router from '@/router';
import { store } from '@/store/index';
import {
  dispatchAdminGetCompanySds,
  dispatchAdminGetCompanySdsData,
  dispatchAdminUpdateCompanySds,
} from '@/store/main/actions';
import { CompanySds } from '@/views/components/views/dashboard/AdminCompanyFileTableProcessing.vue';
import AdminFileUpload from '@/views/components/views/dashboard/AdminFileUpload.vue';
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
const uploadAreaShow = ref<boolean>(false);
const files = ref<Array<File>>([]);
const productFormItems = ref<Array<{ text: string; value: number }>>([]);
const isUploading = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const showData = ref<boolean>(false);
const pdfBlob = ref<string>('');

const props = defineProps({
  fileUuid: {
    type: String,
    default: '',
  },
});

const uploadAreaShowToggle = (): void => {
  uploadAreaShow.value = !uploadAreaShow.value;
};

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
      status_id: StatusId.PROCESSED.value,
      assistant_log_id: sds.value.assistant_logs[0].id,
    },
  };
  const res = await dispatchAdminUpdateCompanySds(store, payload);
  if (res?.status == 200) {
    router.push({ name: 'adminSdsCompleted' });
  }

  isUploading.value = false;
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

onMounted(async (): Promise<void> => {
  await fetchAdminCompanySds();
});
</script>
