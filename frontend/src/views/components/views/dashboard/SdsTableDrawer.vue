<template>
  <v-navigation-drawer :value="showSdsDetailView" absolute right width="70%">
    <v-toolbar elevation="0">
      <v-btn icon @click="closeSdsDetail">
        <v-icon>mdi-close</v-icon>
      </v-btn>
      <v-toolbar-title class="content-title">
        <span v-if="isEditing">SDS編集</span>
        <span v-else>SDS詳細</span>
      </v-toolbar-title>
      <v-btn icon :disabled="!hasPrevSds" @click="showPrevSds">
        <v-icon>mdi-chevron-left</v-icon>
      </v-btn>
      <v-btn icon :disabled="!hasNextSds" @click="showNextSds">
        <v-icon>mdi-chevron-right</v-icon>
      </v-btn>
      <v-spacer></v-spacer>
      <div>最終更新日時: {{ formatToDateTime(updatedAt) }}</div>
      <div v-if="isEditing">
        <v-btn elevation="0" color="error" class="ml-3" @click="endEdit"
          >キャンセル</v-btn
        >
        <v-btn
          elevation="0"
          color="primary"
          class="ml-3"
          @click="updateCompanyFile(), endEdit()"
          >保存</v-btn
        >
      </div>
      <div v-else>
        <v-dialog v-model="dialog" width="500">
          <template v-slot:activator="{ on, attrs }">
            <v-btn
              elevation="0"
              color="error"
              class="ml-3"
              v-bind="attrs"
              v-on="on"
              >削除</v-btn
            >
          </template>
          <BaseFormCard header="表示中のSDSを削除しますか?">
            <template v-slot:content>
              <v-card-text class="mt-2">
                「実行する」をクリックすると、表示しているSDSファイルが削除されます。操作は取り消すことはできません。
              </v-card-text>
            </template>
            <template v-slot:action>
              <BaseCardAction
                isDeletable
                valid
                @delete="closeModal(), deleteCompanyFile(), closeSdsDetail()"
                @deactivate="closeModal()"
              />
            </template>
          </BaseFormCard>
        </v-dialog>
        <v-btn elevation="0" color="primary" class="ml-3" @click="startEdit">
          編集
        </v-btn>
      </div>
    </v-toolbar>
    <v-divider></v-divider>

    <div
      class="main-container d-flex flex-column pt-3 sds-detail-attach fill-height"
    >
      <div class="d-flex flex-row align-center wrap-container pb-5">
        <div class="content-subtitle">SDS名：{{ fileName }}</div>
        <v-spacer></v-spacer>
        <div
          class="d-flex flex-row align-center text-center pdf-display-selector"
        >
          <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
          <v-select
            :disabled="isEditing"
            class="custom-form-item overflow-visible"
            :items="pdfDisplayOptions"
            item-text="name"
            item-value="value"
            v-model="selectedPdfDisplayDetailViewOption"
            hide-details
            dense
            outlined
            label=""
          >
          </v-select>
        </div>
      </div>
      <div class="wrap-container d-flex flex-row" v-if="data">
        <div class="row">
          <div class="col">
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">0. 更新日</div>
              </v-card-text>
              <SdsTableSection0
                :publishedAt="publishedAt"
                :revisedAt="revisedAt"
                :companyName="companyName"
                :productName="productName"
                :statusId="statusId"
                :note="note"
                :isEditing="isEditing"
                @update:publishedAt="updatePublishedAt"
                @update:revisedAt="updateRevisedAt"
                @update:statusId="updateStatusId"
                @update:companyName="updateCompanyName"
                @update:productName="updateProductName"
                @update:note="updateNote"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">1. 会社情報(製造者)</div>
              </v-card-text>
              <SdsTableSection1Manufacturer
                v-for="(d, index) in data.section1.manufacturer"
                :data="d"
                @update:name="updateSection1Manufacturer($event, '1', index)"
                @update:address="updateSection1Manufacturer($event, '2', index)"
                @update:phone="updateSection1Manufacturer($event, '3', index)"
                @deleteData="deleteSection1Manufacturer(index)"
                :isEditing="isEditing"
                :length="data.section1.manufacturer.length"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  v-if="isEditing"
                  x-small
                  @click="addSection1Manufacturer"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">1. 会社情報(輸入者)</div>
              </v-card-text>
              <SdsTableSection1Importer
                v-for="(d, index) in data.section1.importer"
                :data="d"
                @update:name="updateSection1Importer($event, '1', index)"
                @update:address="updateSection1Importer($event, '2', index)"
                @update:phone="updateSection1Importer($event, '3', index)"
                @deleteData="deleteSection1Importer(index)"
                :isEditing="isEditing"
                :length="data.section1.importer.length"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  v-if="isEditing"
                  x-small
                  @click="addSection1Importer"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">2. 危険有害性の要約</div>
              </v-card-text>
              <SdsTableSection2
                :data="data.section2"
                :isEditing="isEditing"
                @update:explosives="updateSection2($event, '27')"
                @update:flammableGases="updateSection2($event, '28')"
                @update:aerosols="updateSection2($event, '29')"
                @update:oxidizingGases="updateSection2($event, '30')"
                @update:gasesUnderPressure="updateSection2($event, '31')"
                @update:flammableLiquids="updateSection2($event, '32')"
                @update:flammableSolids="updateSection2($event, '33')"
                @update:selfReactive="updateSection2($event, '34')"
                @update:pyrophoricLiquids="updateSection2($event, '35')"
                @update:pyrophoricSolids="updateSection2($event, '36')"
                @update:selfHeating="updateSection2($event, '37')"
                @update:substancesAndMixtures="updateSection2($event, '38')"
                @update:oxidizingLiquids="updateSection2($event, '39')"
                @update:oxidizingSolids="updateSection2($event, '40')"
                @update:organicPeroxides="updateSection2($event, '41')"
                @update:corrosiveToMetals="updateSection2($event, '42')"
                @update:desensitizedExplosives="updateSection2($event, '43')"
                @update:acuteToxicityOral="updateSection2($event, '44')"
                @update:acuteToxicityDermal="updateSection2($event, '45')"
                @update:acuteToxicityInhalationGases="
                  updateSection2($event, '46')
                "
                @update:acuteToxicityInhalationVapours="
                  updateSection2($event, '47')
                "
                @update:acuteToxicityInhalationDustsAndMists="
                  updateSection2($event, '48')
                "
                @update:skinCorrosionIrritation="updateSection2($event, '49')"
                @update:seriousEyeDamageIrritation="
                  updateSection2($event, '50')
                "
                @update:respiratorySensitization="updateSection2($event, '51')"
                @update:skinSensitization="updateSection2($event, '52')"
                @update:germCellMutagenicity="updateSection2($event, '53')"
                @update:carcinogenicity="updateSection2($event, '54')"
                @update:reproductiveToxicity="
                  updateSection2ListItem($event, '55')
                "
                @update:specificTargetOrganToxicitySingleExposure="
                  updateSection2ListItem($event, '56')
                "
                @update:specificTargetOrganToxicityRepeatedExposure="
                  updateSection2ListItem($event, '57')
                "
                @update:aspirationHazard="updateSection2($event, '58')"
                @update:hazardousToTheAquaticEnvironmentAcute="
                  updateSection2($event, '59')
                "
                @update:hazardousToTheAquaticEnvironmentLongTerm="
                  updateSection2($event, '60')
                "
                @update:hazardousToTheOzoneLayer="updateSection2($event, '61')"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">2. GHSラベル</div>
              </v-card-text>
              <SdsTableSection2GHS
                :data="data.section2_ghs"
                @update:bomb="updateSection2GHS($event, 'bomb')"
                @update:fire="updateSection2GHS($event, 'fire')"
                @update:fireCircle="updateSection2GHS($event, 'fire_circle')"
                @update:gas="updateSection2GHS($event, 'gas')"
                @update:toxic="updateSection2GHS($event, 'toxic')"
                @update:corrosion="updateSection2GHS($event, 'corrosion')"
                @update:exclamation="updateSection2GHS($event, 'exclamation')"
                @update:health="updateSection2GHS($event, 'health')"
                @update:environment="updateSection2GHS($event, 'environment')"
                :isEditing="isEditing"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">3. 組成及び成分情報</div>
              </v-card-text>
              <SdsTableSection3
                v-for="(d, index) in data.section3"
                :data="d"
                :isEditing="isEditing"
                :length="data.section3.length"
                @update:name="updateSection3($event, '9', index)"
                @update:cscl="updateSection3($event, '10', index)"
                @update:cas="updateSection3Cas($event, '11', index)"
                @update:percentage="updateSection3($event, '12', index)"
                @deleteData="deleteSection3(index)"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  v-if="isEditing"
                  x-small
                  @click="addSection3"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">9. 物理的及び化学的性質</div>
              </v-card-text>
              <SdsTableSection9
                :data="data.section9"
                :isEditing="isEditing"
                @update:condition="updateSection9($event, '19')"
                @update:flashPoint="updateSection9($event, '20')"
                @update:unNumber="updateSection9($event, '21')"
                @update:measurementMethod="updateSection9($event, '25')"
                @update:explosives="updateSection9($event, '27')"
                @update:flammableGases="updateSection9($event, '28')"
                @update:aerosols="updateSection9($event, '29')"
                @update:oxidizingGases="updateSection9($event, '30')"
                @update:gasesUnderPressure="updateSection9($event, '31')"
                @update:flammableLiquids="updateSection9($event, '32')"
                @update:flammableSolids="updateSection9($event, '33')"
                @update:selfReactive="updateSection9($event, '34')"
                @update:pyrophoricLiquids="updateSection9($event, '35')"
                @update:pyrophoricSolids="updateSection9($event, '36')"
                @update:selfHeating="updateSection9($event, '37')"
                @update:substancesAndMixtures="updateSection9($event, '38')"
                @update:oxidizingLiquids="updateSection9($event, '39')"
                @update:oxidizingSolids="updateSection9($event, '40')"
                @update:organicPeroxides="updateSection9($event, '41')"
                @update:corrosiveToMetals="updateSection9($event, '42')"
                @update:desensitizedExplosives="updateSection9($event, '43')"
                @update:acuteToxicityOral="updateSection9($event, '44')"
                @update:acuteToxicityDermal="updateSection9($event, '45')"
                @update:acuteToxicityInhalationGases="
                  updateSection9($event, '46')
                "
                @update:acuteToxicityInhalationVapours="
                  updateSection9($event, '47')
                "
                @update:acuteToxicityInhalationDustsAndMists="
                  updateSection9($event, '48')
                "
                @update:skinCorrosionIrritation="updateSection9($event, '49')"
                @update:seriousEyeDamageIrritation="
                  updateSection9($event, '50')
                "
                @update:respiratorySensitization="updateSection9($event, '51')"
                @update:skinSensitization="updateSection9($event, '52')"
                @update:germCellMutagenicity="updateSection9($event, '53')"
                @update:carcinogenicity="updateSection9($event, '54')"
                @update:reproductiveToxicity="updateSection9($event, '55')"
                @update:specificTargetOrganToxicitySingleExposure="
                  updateSection9($event, '56')
                "
                @update:specificTargetOrganToxicityRepeatedExposure="
                  updateSection9($event, '57')
                "
                @update:aspirationHazard="updateSection9($event, '58')"
                @update:hazardousToTheAquaticEnvironmentAcute="
                  updateSection9($event, '59')
                "
                @update:hazardousToTheAquaticEnvironmentLongTerm="
                  updateSection9($event, '60')
                "
                @update:hazardousToTheOzoneLayer="updateSection9($event, '61')"
              />
            </v-card>
          </div>
          <div
            v-bind:class="{
              'd-none': selectedPdfDisplayDetailViewOption === 'none',
              'col-6': selectedPdfDisplayDetailViewOption === 'default',
              'col-4': selectedPdfDisplayDetailViewOption === 'min',
              'col-8': selectedPdfDisplayDetailViewOption === 'max',
            }"
          >
            <PdfViewer
              v-if="selectedPdfDisplayDetailViewOption != 'none'"
              :pdf="pdf"
              :pdpageScalefApp="pdpageScalefApp"
            >
            </PdfViewer>
          </div>
        </div>
      </div>
    </div>
  </v-navigation-drawer>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue';

import { pdfDisplayOptions } from '@/lib/formItem';
import { formatToDateTime } from '@/lib/formatter';

import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import BaseCardAction from '@/views/components/base/BaseCardAction.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableSection0 from '@/views/components/views/dashboard/SdsTableSection0.vue';
import SdsTableSection1Manufacturer from '@/views/components/views/dashboard/SdsTableSection1Manufacturer.vue';
import SdsTableSection1Importer from '@/views/components/views/dashboard/SdsTableSection1Importer.vue';
import SdsTableSection2 from '@/views/components/views/dashboard/SdsTableSection2.vue';
import SdsTableSection2GHS from '@/views/components/views/dashboard/SdsTableSection2GHS.vue';
import SdsTableSection3, {
  SdsDataDetail,
} from '@/views/components/views/dashboard/SdsTableSection3.vue';
import SdsTableSection9 from '@/views/components/views/dashboard/SdsTableSection9.vue';

const props = defineProps({
  showSdsDetailView: {
    type: Boolean,
    defalt: false,
  },
  pdf: {
    type: String,
    default: '',
  },
  fileName: {
    type: String,
  },
  publishedAt: {
    type: String,
  },
  revisedAt: {
    type: String,
  },
  companyName: {
    type: String,
    required: true,
  },
  productName: {
    type: String,
    required: true,
  },
  updatedAt: {
    type: String,
    required: true,
  },
  statusId: {
    type: Number,
    required: true,
  },
  note: {
    type: String,
    required: true,
  },
  data: {
    type: Object,
  },
  hasPrevSds: {
    type: Boolean,
  },
  hasNextSds: {
    type: Boolean,
  },
});

const emits = defineEmits<{
  (e: 'showPrevSds'): void;
  (e: 'showNextSds'): void;
  (e: 'update:showSdsDetailView', bool: boolean): void;
  (e: 'update:data', d: Object): void;
  (e: 'update:publishedAt', d: Object): void;
  (e: 'update:revisedAt', d: Object): void;
  (e: 'update:companyName', d: Object): void;
  (e: 'update:productName', d: Object): void;
  (e: 'update:productName', d: Object): void;
  (e: 'update:statusId', d: Object): void;
  (e: 'update:note', d: Object): void;
  (e: 'updateCompanyFile'): void;
  (e: 'deleteCompanyFile'): void;
}>();

const dialog = ref<boolean>(false);
let isEditing = ref<boolean>(false);
const selectedPdfDisplayDetailViewOption = ref<string>('none');

const closeModal = (): void => {
  dialog.value = false;
};

const startEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';
  isEditing.value = true;
};

const endEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';
  isEditing.value = false;
};

const showPrevSds = () => {
  emits('showPrevSds');
};

const showNextSds = () => {
  emits('showNextSds');
};

const closeSdsDetail = () => {
  emits('update:showSdsDetailView', false);
  isEditing.value = false;
};

const addSection1Manufacturer = (): void => {
  const updatedData = { ...props.data };
  updatedData['section1']['manufacturer'].push({
    '1': {
      text: '',
      label: '1_Manufacturer_Supplier_name',
      section: 1,
      char_range: [0, 0, 0, 0],
    },
    '2': {
      text: '',
      label: '2_Manufacturer_Supplier_address',
      section: 1,
      char_range: [0, 0, 0, 0],
    },
    '3': {
      text: '',
      label: '3_Manufacturer_Supplier_phone_number',
      section: 1,
      char_range: [0, 0, 0, 0],
    },
  });

  emits('update:data', updatedData);
};

const addSection1Importer = (): void => {
  const updatedData = { ...props.data };
  updatedData['section1']['importer'].push({
    '1': {
      text: '',
      label: '1_Manufacturer_Supplier_name',
      section: 1,
      char_range: [0, 0, 0, 0],
    },
    '2': {
      text: '',
      label: '2_Manufacturer_Supplier_address',
      section: 1,
      char_range: [0, 0, 0, 0],
    },
    '3': {
      text: '',
      label: '3_Manufacturer_Supplier_phone_number',
      section: 1,
      char_range: [0, 0, 0, 0],
    },
  });

  emits('update:data', updatedData);
};

const deleteSection1Manufacturer = (index: number): void => {
  const updatedData = { ...props.data };
  updatedData['section1']['manufacturer'].splice(index, 1);

  emits('update:data', updatedData);
};

const deleteSection1Importer = (index: number): void => {
  const updatedData = { ...props.data };
  updatedData['section1']['importer'].splice(index, 1);

  emits('update:data', updatedData);
};

const updateSection1Manufacturer = (e: Object, key: string, index: number) => {
  const updatedData = { ...props.data };
  updatedData['section1']['manufacturer'][index][key].text = e;

  emits('update:data', updatedData);
};

const updateSection1Importer = (e: Object, key: string, index: number) => {
  const updatedData = { ...props.data };
  updatedData['section1']['importer'][index][key].text = e;

  emits('update:data', updatedData);
};

const updateSection2 = (e: Object, key: string) => {
  const updatedData = { ...props.data };
  updatedData['section2'][key].text = e;

  emits('update:data', updatedData);
};

const updateSection2ListItem = (e: Object, key: string, index: number) => {
  const updatedData = { ...props.data };
  updatedData['section2'][key] = e;

  emits('update:data', updatedData);
};

const updateSection2GHS = (e: Object, key: string) => {
  const updatedData = { ...props.data };
  updatedData['section2_ghs'][key].text = e;

  emits('update:data', updatedData);
};

const updateSection3 = (e: Object, key: string, index: number) => {
  const updatedData = { ...props.data };
  updatedData['section3'][index][key].text = e;

  emits('update:data', updatedData);
};

const updateSection3Cas = (
  e: Array<SdsDataDetail>,
  key: string,
  index: number
) => {
  const updatedData = { ...props.data };
  updatedData['section3'][index][key] = e;

  emits('update:data', updatedData);
};

const deleteSection3 = (index: number): void => {
  const updatedData = { ...props.data };
  updatedData['section3'].splice(index, 1);

  emits('update:data', updatedData);
};

const addSection3 = (): void => {
  const updatedData = { ...props.data };
  updatedData['section3'].push({
    '9': {
      text: '',
      label: '9_Chemical_name',
      section: 3,
      bbox: [0, 0, 0, 0],
      page: 0,
    },
    '10': {
      bbox: [0, 0, 0, 0],
      text: '',
      label: '10_CSCL_number',
      section: 3,
      page: 0,
    },
    '11': [
      {
        bbox: [0, 0, 0, 0],
        page: 0,
        text: '',
        label: '11_CAS_number',
        section: 3,
      },
    ],
    '12': {
      page: 0,
      text: '',
      label: '12_Content_percentage',
      section: 3,
      bbox: [0, 0, 0, 0],
    },
  });

  emits('update:data', updatedData);
};

const updateSection9 = (e: Object, key: string) => {
  const updatedData = { ...props.data };
  updatedData['section9'][key].text = e;

  emits('update:data', updatedData);
};

const updateCompanyFile = () => {
  emits('updateCompanyFile');
};

const deleteCompanyFile = () => {
  emits('deleteCompanyFile');
};

const updatePublishedAt = (e: Object) => {
  emits('update:publishedAt', e);
};

const updateRevisedAt = (e: Object) => {
  emits('update:revisedAt', e);
};

const updateCompanyName = (e: Object) => {
  emits('update:companyName', e);
};

const updateProductName = (e: Object) => {
  emits('update:productName', e);
};

const updateStatusId = (e: Object) => {
  emits('update:statusId', e);
};

const updateNote = (e: Object) => {
  emits('update:note', e);
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayDetailViewOption.value == 'max'
    ? 'page-width'
    : 'page-fit';
});
</script>
