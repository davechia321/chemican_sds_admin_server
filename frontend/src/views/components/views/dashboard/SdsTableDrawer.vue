<template>
  <v-navigation-drawer
    :value="showSdsDetailView"
    absolute
    right
    :width="width"
    permanent
  >
    <v-progress-linear
      v-if="isLoadingSds"
      indeterminate
      color="primary"
      height="10"
    />
    <v-overlay :value="isLoadingSds">
      <div class="text-center text-h4 white--text">
        データを読み込んでいます
      </div>
    </v-overlay>
    <v-toolbar elevation="0">
      <v-btn icon @click="updatePdf(''), closeSdsDetail()">
        <v-icon>mdi-close</v-icon>
      </v-btn>
      <v-toolbar-title class="content-title">
        <span v-if="isEditing">SDS編集</span>
        <span v-else>SDS詳細</span>
      </v-toolbar-title>
      <v-btn icon :disabled="!hasPrevSds" @click="updatePdf(''), showPrevSds()">
        <v-icon>mdi-chevron-left</v-icon>
      </v-btn>
      <v-btn icon :disabled="!hasNextSds" @click="updatePdf(''), showNextSds()">
        <v-icon>mdi-chevron-right</v-icon>
      </v-btn>
      <v-spacer></v-spacer>
      <div>最終更新日時: {{ lastUpdatedAt }}</div>
      <div v-if="isEditing">
        <v-btn elevation="0" color="error" class="ml-3" @click="cancelEdit"
          >キャンセル</v-btn
        >
        <v-btn
          elevation="0"
          color="primary"
          class="ml-3"
          @click="
            resetProductIndex(), updatePdf(''), updateCompanySds(), endEdit()
          "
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
                @delete="
                  updatePdf(''),
                    closeModal(),
                    deleteCompanySds(),
                    closeSdsDetail()
                "
                @deactivate="updatePdf(''), closeModal()"
              />
            </template>
          </BaseFormCard>
        </v-dialog>
        <v-btn
          v-if="readIsAssistantAndMore(store)"
          elevation="0"
          color="primary"
          class="ml-3"
          @click="startEdit"
        >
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
          v-if="pdf != ''"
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
      <div class="wrap-container d-flex flex-row mb-5">
        <div class="row mx-3">
          <div class="mr-1 text-caption">
            URL：<a :href="textToCopy" target="_blank">{{ textToCopy }}</a>
          </div>
          <v-tooltip bottom>
            <span>{{ tooltipMessage }}</span>
            <template v-slot:activator="{ on, attrs }">
              <v-icon @click="copyText" v-bind="attrs" v-on="on">
                mdi-content-copy
              </v-icon>
            </template>
          </v-tooltip>
        </div>
      </div>
      <div class="wrap-container d-flex flex-row">
        <div class="row">
          <div
            v-bind:class="{
              'col-6': selectedPdfDisplayDetailViewOption === 'default',
              'col-8': selectedPdfDisplayDetailViewOption === 'min',
              'col-4': selectedPdfDisplayDetailViewOption === 'max',
              'col-12': selectedPdfDisplayDetailViewOption === 'none',
            }"
          >
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">0. 基礎情報</div>
              </v-card-text>
              <SdsTableSection0
                :createdAt="createdAt"
                :publishedAt="publishedAt"
                :revisedAt="revisedAt"
                :statusId="statusId"
                :note="note"
                :isEditing="isEditing"
                :productFormItems="productFormItems"
                :statusList="statusList"
                :productIndex.sync="productIndex"
                :products="products"
                @update:publishedAt="updatePublishedAt"
                @update:revisedAt="updateRevisedAt"
                @update:statusId="updateStatusId"
                @update:note="updateNote"
                @update:products="updateProducts"
                @update:productFormItems="updateProductFormItems"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">
                  1. 化学品及び会社情報(製造者)
                </div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection1Manufacturer
                v-for="(manufacturer, index) in products[productIndex]
                  ?.sds_section1_manufacturers ?? []"
                :manufacturer="manufacturer"
                @update:manufacturer="
                  updateSection1Manufacturers($event, index)
                "
                :isEditing="isEditing"
                :isValid.sync="
                  isValidSection1Manufacturers[productIndex][index]
                "
                :index="index"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  x-small
                  v-if="isEditing && products.length"
                  @click="addSection1Manufacturer"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">
                  1. 化学品及び会社情報(輸入者・販売者)
                </div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection1Importer
                v-for="(importer, index) in products[productIndex]
                  ?.sds_section1_importers ?? []"
                :importer="importer"
                @update:importer="updateSection1Importers($event, index)"
                :isEditing="isEditing"
                :isValid.sync="isValidSection1Importers[productIndex][index]"
                :index="index"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  x-small
                  v-if="isEditing && products.length"
                  @click="addSection1Importer"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">2. 危険有害性の要約</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection2Ghs
                :isValid.sync="isValidSection2Ghs[productIndex]"
                :isEditing="isEditing"
                v-if="!!products[productIndex]"
                :sdsSection2Ghs="products[productIndex].sds_section2_ghs"
                :reproductiveToxicities="
                  products[productIndex]
                    .sds_section2_ghs_reproductive_toxicities
                "
                :specificTargetOrganToxicitySingleExposures="
                  products[productIndex]
                    .sds_section2_ghs_toxicity_single_exposures
                "
                :specificTargetOrganToxicityRepeatedExposures="
                  products[productIndex]
                    .sds_section2_ghs_toxicity_repeated_exposures
                "
                @update:sdsSection2Ghs="updateSection2Ghs"
                @update:reproductiveToxicities="updateReproductiveToxicities"
                @update:specificTargetOrganToxicitySingleExposures="
                  updateSpecificTargetOrganToxicitySingleExposures
                "
                @update:specificTargetOrganToxicityRepeatedExposures="
                  updateSpecificTargetOrganToxicityRepeatedExposures
                "
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">2. GHSラベル</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>
              <SdsTableSection2Label
                v-if="products.length"
                :isValid.sync="isValidSection2Label[productIndex]"
                :sdsSection2Label="products[productIndex].sds_section2_label"
                @update:sdsSection2Label="updateSection2Label"
                :isEditing="isEditing"
              />
            </v-card>
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">3. 組成及び成分情報</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>

              <SdsTableSection3NewUI
                v-if="products.length"
                :productIndex.sync="productIndex"
                :products="products"
                :section3="products[productIndex].sds_section3"
                :isEditing="isEditing"
                @update:section3="updateSection3"
              />
              <v-card-actions class="d-flex justify-center">
                <v-btn
                  fab
                  color="primary"
                  v-if="isEditing && products.length"
                  x-small
                  @click="addSection3"
                >
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-card-actions>
            </v-card>

            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">8. 曝露限界値</div>
              </v-card-text>
              <div class="mx-auto mb-5 ml-5">
                <div class="text-subtitle-1">皮膚の保護具</div>
                <SdsTableSection8
                  :isValid.sync="isValidSection8[index]"
                  v-for="(section8, index) in sdsSection8List"
                  :section8="section8"
                  :isEditing="isEditing"
                  @update:section8="updateSection8($event, index)"
                />
                <div class="d-flex justify-center">
                  <v-btn
                    fab
                    color="primary"
                    x-small
                    v-if="isEditing"
                    @click="addSection8"
                  >
                    <v-icon> mdi-plus </v-icon>
                  </v-btn>
                </div>
              </div>
              <!-- section8 exposure -->

              <SdsTableSection8ExposureNewUI
                v-if="products.length"
                :acgihs="currentAcgihs"
                :jsohs="currentJsohs"
                :dnelDmels="currentDnelDmels"
                :products="products"
                :productIndex.sync="productIndex"
                :isEditing="isEditing"
                @update:acgih="updateSection8ACGIH"
                @update:jsoh="updateSection8JSOH"
                @update:dnelDmel="updateSection8DNELDMEL"
              />
              <!--  -->

            </v-card>

            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">9. 物理的及び化学的性質</div>
                <v-chip label small class="primary body-1 my-1" v-if="isEditing"
                  >製品を選択すると入力できるようになります</v-chip
                >
              </v-card-text>

              <SdsTableSection9NewUI
                v-if="products.length"
                :productIndex.sync="productIndex"
                :products="products"
                :section9="products[productIndex].sds_section9_list"
                :isEditing="isEditing"
                @update:section9="updateSection9"
              />
            </v-card>

            <!-- Section14 -->
            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">14. 輸送上の注意</div>
              </v-card-text>
              <SdsTableSection14
                :isValid.sync="isValidSection14"
                :isEditing="isEditing"
                :unNumber="unNumber"
                @update:unNumber="updateUnNumber"
              />
            </v-card>

            <v-card elevation="0" class="mx-auto sds-detail-table mb-5">
              <v-card-text>
                <div class="content-subtitle">15. 適用法令</div>
              </v-card-text>

              <!-- Section15 -->
              <div elevation="0" class="mx-auto mb-5 ml-5">
                <SdsTableSection15NewUI
                  v-if="products.length"
                  :section3="products[productIndex].sds_section3.material_list"
                  :productIndex.sync="productIndex"
                  :products="products"
                  :section15="currentSection15"
                  :isEditing="isEditing"
                  @update:section15="updateSection15"
                />
              </div>
            </v-card>
          </div>
          <div
            v-bind:class="{
              'col-6': selectedPdfDisplayDetailViewOption === 'default',
              'col-4': selectedPdfDisplayDetailViewOption === 'min',
              'col-8': selectedPdfDisplayDetailViewOption === 'max',
              'd-none': selectedPdfDisplayDetailViewOption === 'none',
            }"
          >
            <PdfViewer
              v-if="selectedPdfDisplayDetailViewOption != 'none'"
              :fileName="props.fileName"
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
import {
  PropType,
  computed,
  onBeforeMount,
  onMounted,
  ref,
  watch,
  watchEffect,
} from 'vue';
import { DateTime } from 'luxon';

import { FormItem } from '@/interfaces/lib/model';
import { RoleId } from '@/lib/enum';
import {
  Sds,
  SdsSection1Importer,
  SdsSection1Manufacturer,
  SdsSection2Label,
  SdsSection2GhsReproductiveToxicity,
  SdsSection2Ghs,
  SdsSection2GhsToxicityRepeatedExposure,
  SdsSection2GhsToxicitySingleExposure,
  SdsSection8,
  SdsSection8ACGIH,
  SdsSection8DNELDMEL,
  SdsSection8JSOH,
  SdsSection9,
  SdsSection15,
} from '@/interfaces/model/general/sds';
import { pdfDisplayOptions } from '@/lib/formItem';
import { formatToDateTime } from '@/lib/formatter';
import { store } from '@/store/index';
import { SdsProduct } from '@/interfaces/model/general/sds';
import { readUserProfile, readIsAssistantAndMore } from '@/store/main/getters';
import BaseCardAction from '@/views/components/base/BaseCardAction.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsTableSection0 from '@/views/components/views/dashboard/SdsTableSection0.vue';
import SdsTableSection14 from '@/views/components/views/dashboard/SdsTableSection14.vue';
import SdsTableSection15 from '@/views/components/views/dashboard/SdsTableSection15.vue';
import SdsTableSection1Importer from '@/views/components/views/dashboard/SdsTableSection1Importer.vue';
import SdsTableSection1Manufacturer from '@/views/components/views/dashboard/SdsTableSection1Manufacturer.vue';
import SdsTableSection2Ghs from '@/views/components/views/dashboard/SdsTableSection2GHS.vue';
import SdsTableSection2Label from '@/views/components/views/dashboard/SdsTableSection2Label.vue';
import SdsTableSection3NewUI from '@/views/components/views/dashboard/SdsTableSection3NewUI.vue';
import SdsTableSection8 from '@/views/components/views/dashboard/SdsTableSection8.vue';
import SdsTableSection8ACGIH from '@/views/components/views/dashboard/SdsTableSection8ACGIH.vue';
import SdsTableSection8DNELDMEL from '@/views/components/views/dashboard/SdsTableSection8DNELDMEL.vue';
import SdsTableSection8JSOH from '@/views/components/views/dashboard/SdsTableSection8JSOH.vue';
import SdsTableSection8ExposureNewUI from '@/views/components/views/dashboard/SdsTableSection8ExposureNewUI.vue';
import SdsTableSection9 from '@/views/components/views/dashboard/SdsTableSection9.vue';
import SdsTableSection9NewUI from '@/views/components/views/dashboard/SdsTableSection9NewUI.vue';
import SdsTableSection15NewUI from '@/views/components/views/dashboard/SdsTableSection15NewUI.vue';

const props = defineProps({
  productFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
  },
  materialFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
  },
  casFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
  },
  statusList: {
    type: Array as PropType<Array<FormItem>>,
    default: () => [],
  },
  isEditing: {
    type: Boolean,
    defalt: false,
  },
  isLoadingSds: {
    type: Boolean,
    defalt: false,
  },
  showSdsDetailView: {
    type: Boolean,
    defalt: false,
  },
  pdf: {
    type: String,
    default: '',
  },
  uuid: {
    type: String,
    default: '',
    required: true,
  },
  fileName: {
    type: String,
  },
  publishedAt: {
    type: String as PropType<string | null>,
    required: false,
    default: null,
  },
  revisedAt: {
    type: String as PropType<string | null>,
    required: false,
    default: null,
  },
  createdAt: {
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
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
  },
  sdsSection8List: {
    type: Array as PropType<Array<SdsSection8>>,
    required: true,
    default: () => [],
  },
  unNumber: {
    type: String,
    required: true,
  },
  hasPrevSds: {
    type: Boolean,
  },
  hasNextSds: {
    type: Boolean,
  },
  width: {
    type: String,
    default: '70%',
    required: false,
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', bool: boolean): void;
  (e: 'update:isEditing', bool: boolean): void;
  (e: 'showPrevSds'): void;
  (e: 'showNextSds'): void;
  (e: 'update:showSdsDetailView', bool: boolean): void;
  (e: 'update:productFormItems', data: Array<FormItem>): void;
  (e: 'update:materialFormItems', data: Array<FormItem>): void;
  (e: 'update:casFormItems', data: Array<FormItem>): void;
  (e: 'update:data', d: Object): void;
  (e: 'update:publishedAt', d: Object): void;
  (e: 'update:revisedAt', d: Object): void;
  (e: 'update:statusId', d: Object): void;
  (e: 'update:note', d: Object): void;
  (e: 'update:pdf', d: Object): void;
  (e: 'updateCompanySds'): void;
  (e: 'deleteCompanySds'): void;
  (e: 'update:products', d: Array<SdsProduct>): void;
  (e: 'update:sdsSection8List', data: Array<SdsSection8>): void;
  (e: 'update:unNumber', data: string): void;
  (e: 'cancelEdit'): void;
}>();

const dialog = ref<boolean>(false);
const isValidSection1Manufacturers = ref<Array<Array<boolean>>>([]);
const isValidSection1Importers = ref<Array<Array<boolean>>>([]);
const isValidSection2Ghs = ref<Array<boolean>>([]);
const isValidSection2Label = ref<Array<boolean>>([]);
const isValidSection3 = ref<Array<Array<boolean>>>([]);
const isValidSection8 = ref<Array<boolean>>([]);
const isValidSection8ACGIH = ref<Array<Array<boolean>>>([]);
const isValidSection8JSOH = ref<Array<Array<boolean>>>([]);
const isValidSection8DNELDMEL = ref<Array<Array<boolean>>>([]);
const isValidSection9 = ref<Array<Array<boolean>>>([]);
const isValidSection14 = ref<boolean>(false);
const isValidSection15 = ref<Array<Array<boolean>>>([]);
const selectedPdfDisplayDetailViewOption = ref<string>('default');
const productIndex = ref<number>(0);

const textToCopy = ref<string>('');
const tooltipMessage = ref<string>('コピーする');

const generateUrl = (): string => {
  const protocol = window.location.protocol;
  const host = window.location.host;
  const url = `${protocol}//${host}/#/dashboard/sds/index?uuid=${props.uuid}&name=${props.fileName}`;
  return url;
};

const copyText = async () => {
  try {
    await navigator.clipboard.writeText(textToCopy.value);
    tooltipMessage.value = 'コピーしました！';
    setTimeout(() => {
      tooltipMessage.value = 'コピーする';
    }, 2000);
  } catch (err) {
    tooltipMessage.value = 'コピーに失敗しました。';
  }
};

const getFilteredSection15List = (isApplicable) => {
  return (
    props.products[productIndex.value]?.sds_section15_list?.filter(
      (section15) => section15.applicable === isApplicable
    ) ?? []
  );
};

const closeModal = (): void => {
  dialog.value = false;
};

const startEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';

  updateIsEditing(true);
};

// 保存完了時とキャンセル時で挙動を変える。キャンセルをクリックしたら入力前に戻るようにする
const cancelEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';

  emits('cancelEdit');
  updateIsEditing(false);
};

const endEdit = () => {
  selectedPdfDisplayDetailViewOption.value = 'none';

  updateIsEditing(false);
};

const findIndexOfApplicable = (data, index, applicable) => {
  let count = 0;
  for (let i = 0; i < data.length; i++) {
    if (data[i].applicable === applicable) {
      if (count === index) {
        return i;
      }
      count++;
    }
  }
  return -1;
};

const currentAcgihs = computed((): Array<SdsSection8ACGIH> => {
  return props.products[productIndex.value]?.sds_section8_acgih_list;
});

const currentJsohs = computed((): Array<SdsSection8JSOH> => {
  return props.products[productIndex.value]?.sds_section8_jsoh_list;
});

const currentDnelDmels = computed((): Array<SdsSection8DNELDMEL> => {
  return props.products[productIndex.value]?.sds_section8_dnel_dmel_list;
});

const currentSection15 = computed((): Array<SdsSection15> => {
  return props.products[productIndex.value]?.sds_section15_list;
});

const showPrevSds = () => {
  emits('showPrevSds');
};

const showNextSds = () => {
  emits('showNextSds');
};

const closeSdsDetail = () => {
  emits('update:showSdsDetailView', false);

  updateIsEditing(false);
};

const updateProductFormItems = (data: Array<FormItem>): void => {
  emits('update:productFormItems', data);
};

const updateMaterialFormItems = (data: Array<FormItem>): void => {
  emits('update:materialFormItems', data);
};

const updateCasFormItems = (data: Array<FormItem>): void => {
  emits('update:casFormItems', data);
};

const updateProducts = (data: Array<SdsProduct>): void => {
  emits('update:products', data);
};

const addSection1Manufacturer = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_manufacturers.push({
    id: 0,
    sds_id: props.uuid,
    sds_product_id: updatedData[productIndex.value].id,
    name: '',
    address: '',
    phone: '',
    email: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection1Manufacturers.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection1Importer = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_importers.push({
    id: 0,
    sds_id: props.uuid,
    sds_product_id: updatedData[productIndex.value].id,
    name: '',
    address: '',
    phone: '',
    email: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection1Importers.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection3 = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section3_list.push({
    id: 0,
    sds_id: props.uuid,
    sds_product_id: updatedData[productIndex.value].id,
    material_name: '',
    concentration: '',
    encs_number: '',
    ishl_number: '',
    concentration_inequarity_sign_min: '',
    concentration_inequarity_sign_max: '',
    concentration_unit: '',
    concentration_min: 0,
    concentration_max: 0,
    cas_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection3.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection8 = (): void => {
  const updatedData = [...props.sdsSection8List];
  updatedData.push({
    id: 0,
    sds_id: props.uuid,
    skin_protection: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection8.value.push(false);

  emits('update:sdsSection8List', updatedData);
};

const addSection8ACGIH = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_acgih_list.push({
    id: 0,
    sds_id: props.uuid,
    sds_product_id: updatedData[productIndex.value].id,
    category: '',
    ppm: 0,
    amount: 0,
    other: '',
    concentration_unit: 'ppm',
    amount_unit: 'mg/m3',
    material_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection8ACGIH.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection8DNELDMEL = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_dnel_dmel_list.push({
    id: 0,
    sds_id: props.uuid,
    sds_product_id: updatedData[productIndex.value].id,
    category_user: '',
    category_term: '',
    category_dust_route: '',
    category_measurement: '',
    ppm: 0,
    amount: 0,
    concentration_unit: 'ppm',
    amount_unit: 'mg/m3',
    other: '',
    material_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection8DNELDMEL.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection8JSOH = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_jsoh_list.push({
    id: 0,
    sds_id: props.uuid,
    sds_product_id: updatedData[productIndex.value].id,
    category_concentration: '',
    category_dust: '',
    category_dust_respirable: '',
    ppm: 0,
    amount: 0,
    concentration_unit: 'ppm',
    amount_unit: 'mg/m3',
    other: '',
    material_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection8JSOH.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection9 = (): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section9_list.push({
    id: 0,
    sds_id: props.uuid,
    sds_product_id: updatedData[productIndex.value].id,
    condition: '',
    flash_point: '',
    physical_condition: '',
    form: '',
    measurement_method: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection9.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const addSection15 = (applicable: number): void => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section15_list.push({
    id: 0,
    sds_id: props.uuid,
    sds_product_id: updatedData[productIndex.value].id,
    law: '',
    regulation1: '',
    regulation2: '',
    regulation3: '',
    regulation4: '',
    regulation5: '',
    applicable: !!applicable,
    material_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  isValidSection15.value[productIndex.value].push(false);

  emits('update:products', updatedData);
};

const updateSection1Manufacturers = (
  e: SdsSection1Manufacturer,
  index: number
) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_manufacturers[index] = e;

  emits('update:products', updatedData);
};

const updateSection1Importers = (e: SdsSection1Importer, index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section1_importers[index] = e;

  emits('update:products', updatedData);
};

const updateSection2Ghs = (e: SdsSection2Ghs) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_ghs = e;

  emits('update:products', updatedData);
};

const updateSection2Label = (e: SdsSection2Label) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_label = e;

  emits('update:products', updatedData);
};

const updateReproductiveToxicities = (e: Array<SdsSection2GhsReproductiveToxicity>) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_ghs_reproductive_toxicities = e;

  emits('update:products', updatedData);
};

const updateSpecificTargetOrganToxicitySingleExposures = (
  e: Array<SdsSection2GhsToxicitySingleExposure>
) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_ghs_toxicity_single_exposures =
    e;

  emits('update:products', updatedData);
};

const updateSpecificTargetOrganToxicityRepeatedExposures = (
  e: Array<SdsSection2GhsToxicityRepeatedExposure>
) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section2_ghs_toxicity_repeated_exposures =
    e;

  emits('update:products', updatedData);
};

const updateSection3 = (e: SdsSection3, index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section3_list[index] = e;

  emits('update:products', updatedData);
};

const updateSection8 = (e: SdsSection8, section8Index: number) => {
  const updatedData = [...props.sdsSection8List];
  updatedData[section8Index] = e;

  emits('update:sdsSection8List', updatedData);
};

const updateSection8ACGIH = (e: SdsSection8ACGIH, section8Index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_acgih_list[section8Index] = e;

  emits('update:products', updatedData);
};

const updateSection8DNELDMEL = (
  e: SdsSection8DNELDMEL,
  section8Index: number
) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_dnel_dmel_list[section8Index] =
    e;

  emits('update:products', updatedData);
};

const updateSection8JSOH = (e: SdsSection8JSOH, section8Index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section8_jsoh_list[section8Index] = e;

  emits('update:products', updatedData);
};

const updateSection9 = (e: SdsSection9, index: number) => {
  const updatedData = [...props.products];
  updatedData[productIndex.value].sds_section9_list[index] = e;

  emits('update:products', updatedData);
};

const updateUnNumber = (e: string) => {
  emits('update:unNumber', e);
};

const updateSection15 = (e: SdsSection15, section15Index: number) => {
  const updatedData = [...props.products];
  const data = updatedData[productIndex.value].sds_section15_list;
  const indexOfApplicable = findIndexOfApplicable(
    data,
    section15Index,
    e.applicable
  );

  data.splice(indexOfApplicable, 1, e);
  isValidSection15.value[productIndex.value].splice(section15Index, 1);

  emits('update:products', updatedData);
};

const resetProductIndex = () => {
  productIndex.value = 0;
};

const updateIsEditing = (e: boolean) => {
  emits('update:isEditing', e);
};

const updateCompanySds = () => {
  emits('updateCompanySds');
};

const deleteCompanySds = () => {
  emits('deleteCompanySds');
};

const updatePublishedAt = (e: Object) => {
  emits('update:publishedAt', e);
};

const updateRevisedAt = (e: Object) => {
  emits('update:revisedAt', e);
};

const updateStatusId = (e: Object) => {
  emits('update:statusId', e);
};

const updateNote = (e: Object) => {
  emits('update:note', e);
};

const updatePdf = (e: Object) => {
  emits('update:pdf', e);
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayDetailViewOption.value == 'max'
    ? 'page-width'
    : 'page-fit';
});

watchEffect((): void => {
  const isValid =
    isValidSection1Manufacturers.value.flat().every((value) => value == true) &&
    isValidSection1Importers.value.flat().every((value) => value == true) &&
    isValidSection2Ghs.value.flat().every((value) => value == true) &&
    isValidSection2Label.value.flat().every((value) => value == true) &&
    isValidSection3.value.flat().every((value) => value == true) &&
    isValidSection8.value.every((value) => value == true) &&
    isValidSection8ACGIH.value.flat().every((value) => value == true) &&
    isValidSection8JSOH.value.flat().every((value) => value == true) &&
    isValidSection8DNELDMEL.value.flat().every((value) => value == true) &&
    isValidSection9.value.flat().every((value) => value == true) &&
    isValidSection14.value &&
    isValidSection15.value.flat().every((value) => value == true);
  emits('update:isValid', isValid);
});

const lastUpdatedAt = computed((): string => {
  const updatedAtList: Array<string> = [];
  updatedAtList.push(props.updatedAt);
  for (const product of props.products) {
    updatedAtList.push(product.updated_at);
    updatedAtList.push(product.sds_section2_ghs.updated_at);
    updatedAtList.push(product.sds_section2_label.updated_at);
    updatedAtList.push(
      ...product.sds_section1_importers.map((x) => x.updated_at)
    );
    updatedAtList.push(
      ...product.sds_section1_manufacturers.map((x) => x.updated_at)
    );
    updatedAtList.push(
      ...product.sds_section2_ghs_reproductive_toxicities.map(
        (x) => x.updated_at
      )
    );
    updatedAtList.push(
      ...product.sds_section2_ghs_toxicity_repeated_exposures.map(
        (x) => x.updated_at
      )
    );
    updatedAtList.push(
      ...product.sds_section2_ghs_toxicity_single_exposures.map(
        (x) => x.updated_at
      )
    );
    updatedAtList.push(...product.sds_section9_list.map((x) => x.updated_at));

    for (const material of product.sds_section3.material_list) {
      updatedAtList.push(...material.cas_list.map(x => x.updated_at));
      updatedAtList.push(material.updated_at);
    }

    for (const section8 of product.sds_section8_acgih_list) {
      updatedAtList.push(...section8.material_list.map((x) => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);
        updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      }
    }

    for (const section8 of product.sds_section8_jsoh_list) {
      updatedAtList.push(...section8.material_list.map((x) => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);
        updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      }
    }

    for (const section8 of product.sds_section8_dnel_dmel_list) {
      updatedAtList.push(...section8.material_list.map((x) => x.updated_at));
      updatedAtList.push(section8.updated_at);
      for (const material of section8.material_list) {
        updatedAtList.push(material.updated_at);
        updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      }
    }

    for (const section15 of product.sds_section15_list) {
      updatedAtList.push(...section15.material_list.map((x) => x.updated_at));
      updatedAtList.push(section15.updated_at);
      for (const material of section15.material_list) {
        updatedAtList.push(material.updated_at);
        updatedAtList.push(...material.cas_list.map((x) => x.updated_at));
      }
    }
  }
  updatedAtList.push(...props.sdsSection8List.map((x) => x.updated_at));
  const maxUpdatedAt = DateTime.max(
    ...updatedAtList.map((x) => DateTime.fromISO(x))
  );

  return maxUpdatedAt.setZone('Asia/Tokyo').toFormat('yyyy/MM/dd HH:mm');
});

onBeforeMount(() => {
  isValidSection1Importers.value = props.products.map((product) => {
    return product.sds_section1_importers.map((acgih) => {
      return true;
    });
  });
  isValidSection1Manufacturers.value = props.products.map((product) => {
    return product.sds_section1_manufacturers.map((acgih) => {
      return true;
    });
  });
  isValidSection2Ghs.value = props.products.map((product) => {
    return true;
  });
  isValidSection2Label.value = props.products.map((product) => {
    return true;
  });
  isValidSection3.value = props.products.map((product) => {
    return product.sds_section3.material_list.map((acgih) => {
      return true;
    });
  });
  isValidSection8ACGIH.value = props.products.map((product) => {
    return product.sds_section8_acgih_list.map((acgih) => {
      return true;
    });
  });
  isValidSection8JSOH.value = props.products.map((product) => {
    return product.sds_section8_jsoh_list.map((acgih) => {
      return true;
    });
  });
  isValidSection8DNELDMEL.value = props.products.map((product) => {
    return product.sds_section8_dnel_dmel_list.map((acgih) => {
      return true;
    });
  });
  isValidSection15.value = props.products.map((product) => {
    return product.sds_section15_list.map((x) => {
      return true;
    });
  });
  isValidSection9.value = props.products.map((product) => {
    return product.sds_section9_list.map((acgih) => {
      return true;
    });
  });
});

watch(
  () => props.products,
  (next, prev) => {
    if (next.length != prev.length) {
      isValidSection1Importers.value = next.map((product) => {
        return product.sds_section1_importers.map((x) => {
          return true;
        });
      });
      isValidSection1Manufacturers.value = next.map((product) => {
        return product.sds_section1_manufacturers.map((x) => {
          return true;
        });
      });
      isValidSection2Ghs.value = props.products.map((product) => {
        return true;
      });
      isValidSection2Label.value = props.products.map((product) => {
        return true;
      });
      isValidSection3.value = next.map((product) => {
        return product.sds_section3.material_list.map((x) => {
          return true;
        });
      });
      isValidSection8ACGIH.value = next.map((product) => {
        return product.sds_section8_acgih_list.map((x) => {
          return true;
        });
      });
      isValidSection8JSOH.value = next.map((product) => {
        return product.sds_section8_jsoh_list.map((x) => {
          return true;
        });
      });
      isValidSection8DNELDMEL.value = next.map((product) => {
        return product.sds_section8_dnel_dmel_list.map((x) => {
          return true;
        });
      });
      isValidSection9.value = next.map((product) => {
        return product.sds_section9_list.map((x) => {
          return true;
        });
      });
      isValidSection15.value = next.map((product) => {
        return product.sds_section15_list.map((x) => {
          return true;
        });
      });
    }
  },
  { deep: true }
);

watch(
  () => props.uuid,
  (newUuid, oldUuid) => {
    if (newUuid !== oldUuid) {
      const url = generateUrl();
      textToCopy.value = url;
    }
  }
);

onMounted(() => {
  const url = generateUrl();
  textToCopy.value = url;
});
</script>
