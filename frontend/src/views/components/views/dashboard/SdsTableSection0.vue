<template>
  <v-form
    class="sds-table-section0"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="content-item-title col-4">PDFアップロード日</td>
          <td>
            <div>{{ !!createdAt ? formatToDate(createdAt) : '' }}</div>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">SDS作成日</td>
          <td v-if="!isEditing">
            <div>{{ !!publishedAt ? formatToDate(publishedAt) : '' }}</div>
          </td>
          <td v-else>
            <v-dialog
              ref="dialog"
              v-model="modalPublishedAt"
              label="SDS作成日"
              width="290px"
            >
              <template v-slot:activator="{ on, attrs }">
                <v-text-field
                  :value="formatToDate(publishedAt)"
                  @click:clear="updatePublishedAt(null)"
                  label="SDS作成日"
                  prepend-icon="mdi-calendar"
                  readonly
                  clearable
                  v-bind="attrs"
                  v-on="on"
                ></v-text-field>
              </template>
              <v-date-picker
                :value="publishedAt"
                @input="updatePublishedAt"
                locale="ja"
                scrollable
              >
                <v-spacer></v-spacer>
                <v-btn text color="primary" @click="closeDatePicker">OK</v-btn>
              </v-date-picker>
            </v-dialog>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">SDS改訂日</td>
          <td v-if="!isEditing">
            <div>{{ !!revisedAt ? formatToDate(revisedAt) : '' }}</div>
          </td>
          <td v-else>
            <v-dialog
              ref="dialog"
              v-model="modalRevisedAt"
              label="SDS改訂日"
              width="290px"
            >
              <template v-slot:activator="{ on, attrs }">
                <v-text-field
                  :value="formatToDate(revisedAt)"
                  @click:clear="updateRevisedAt(null)"
                  label="SDS改訂日"
                  prepend-icon="mdi-calendar"
                  readonly
                  clearable
                  v-bind="attrs"
                  v-on="on"
                ></v-text-field>
              </template>
              <v-date-picker
                :value="revisedAt"
                @input="updateRevisedAt"
                locale="ja"
                scrollable
              >
                <v-spacer></v-spacer>
                <v-btn text color="primary" @click="closeDatePicker">OK</v-btn>
              </v-date-picker>
            </v-dialog>
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">ステータス</td>
          <td v-if="!isEditing">
            <div>{{ StatusId.fromStatusId(statusId).text }}</div>
          </td>
          <td v-else>
            <v-select
              :value="statusId"
              @input="updateStatusId"
              :items="statusList"
              label="ステータス"
              :disabled="!readHasAdminAccess(store)"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">備考欄</td>
          <td v-if="!isEditing">
            <div>{{ note }}</div>
          </td>
          <td v-else>
            <v-textarea :value="note" @input="updateNote" label="備考欄" />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">製品情報</td>
          <td>
            <v-combobox
              :value="selectedItem"
              @input="updateProductIndex"
              :items="productFormItems"
              :disabled="!products.length"
              @update:search-input="updateProductName($event, productIndex)"
              label="製品名の変更(製品名を入力してください)"
              :rules="[hasNoNullTextItem]"
            >
              <template v-slot:no-data>
                <v-dialog
                  v-if="isEditing && !productFormItems.length"
                  v-model="modalAddProduct"
                  width="500"
                >
                  <template v-slot:activator="dialogActivator">
                    <v-list-item
                      ripple
                      @mousedown.prevent
                      v-on="dialogActivator.on"
                      v-bind="dialogActivator.attr"
                      style="cursor: pointer"
                      @click="openAddProductModal"
                    >
                      <v-list-item-action>
                        <v-icon> mdi-plus-circle-outline </v-icon>
                      </v-list-item-action>
                      <v-list-item-content>
                        <v-list-item-title>
                          製品を追加する(選択中の製品の第2,3,8,9,15章のデータもコピーされます)
                        </v-list-item-title>
                      </v-list-item-content>
                    </v-list-item>
                  </template>

                  <v-card>
                    <v-card-title class="text-h5 lighten-2">
                      製品を追加しますか
                    </v-card-title>

                    <v-divider></v-divider>

                    <v-card-actions>
                      <v-btn color="gray" text @click="closeAddProductModal">
                        キャンセル
                      </v-btn>
                      <v-spacer></v-spacer>
                      <v-btn
                        color="primary"
                        text
                        @click="addProduct(), closeAddProductModal()"
                      >
                        追加する
                      </v-btn>
                    </v-card-actions>
                  </v-card>
                </v-dialog>
              </template>
              <template v-slot:prepend-item>
                <v-dialog
                  v-if="isEditing && productFormItems.length"
                  v-model="modalAddProduct"
                  width="500"
                >
                  <template v-slot:activator="dialogActivator">
                    <v-list-item
                      ripple
                      @mousedown.prevent
                      @click="modalAddProduct = true"
                      v-on="dialogActivator.on"
                      v-bind="dialogActivator.attr"
                      style="cursor: pointer"
                    >
                      <v-list-item-action>
                        <v-icon> mdi-plus-circle-outline </v-icon>
                      </v-list-item-action>
                      <v-list-item-content>
                        <v-list-item-title>
                          製品を追加する(選択中の製品の第2,3,8,9,15章のデータもコピーされます)
                        </v-list-item-title>
                      </v-list-item-content>
                    </v-list-item>
                  </template>

                  <v-card>
                    <v-card-title class="text-h5 lighten-2">
                      製品を追加しますか
                    </v-card-title>

                    <v-divider></v-divider>

                    <v-card-actions>
                      <v-btn color="gray" text @click="closeAddProductModal">
                        キャンセル
                      </v-btn>
                      <v-spacer></v-spacer>
                      <v-btn
                        color="primary"
                        text
                        @click="addProduct(), closeAddProductModal()"
                      >
                        追加する
                      </v-btn>
                    </v-card-actions>
                  </v-card>
                </v-dialog>
                <v-divider class="mt-2"></v-divider>
              </template>

              <template v-slot:item="vSelectActivator">
                <v-list-item
                  v-on="vSelectActivator.on"
                  v-bind="vSelectActivator.attrs"
                  #default="{ active }"
                  :disabled="vSelectActivator.item.disabled"
                >
                  <v-list-item-content>
                    <v-list-item-title>
                      <v-row no-gutters align="center">
                        <span>{{ vSelectActivator.item.text }}</span>
                        <v-spacer></v-spacer>
                        <v-tooltip top v-if="isEditing">
                          <template v-slot:activator="tooltipActivator">
                            <v-icon
                              @click.stop.prevent="
                                openDeleteProductModal(),
                                  (selectedProductIndex =
                                    vSelectActivator.item.value)
                              "
                              v-on="tooltipActivator.on"
                              v-bind="tooltipActivator.attrs"
                              color="red"
                              style="cursor: pointer"
                            >
                              mdi-close-circle-outline
                            </v-icon>
                          </template>
                          <span>この製品を削除します</span>
                        </v-tooltip>
                      </v-row>
                    </v-list-item-title>
                  </v-list-item-content>
                </v-list-item>
              </template>
              <template v-slot:append-outer>
                <v-dialog
                  v-if="isEditing"
                  v-model="modalAddProduct"
                  width="500"
                >
                  <template v-slot:activator="dialogActivator">
                    <v-tooltip bottom v-if="isEditing">
                      <template v-slot:activator="tooltipActivator">
                        <v-icon
                          v-on="(tooltipActivator.on, dialogActivator.on)"
                          v-bind="
                            (tooltipActivator.attrs, dialogActivator.attrs)
                          "
                          @click="openAddProductModal"
                          style="cursor: pointer"
                          color="success"
                          >mdi-plus-circle</v-icon
                        >
                      </template>
                      <span
                        >クリックすると製品を追加します(選択中の製品の第2,3,8,9,15章のデータもコピーされます)</span
                      >
                    </v-tooltip>
                  </template>

                  <v-card>
                    <v-card-title class="text-h5 lighten-2">
                      製品を追加しますか
                    </v-card-title>

                    <v-divider></v-divider>

                    <v-card-actions>
                      <v-btn color="gray" text @click="closeAddProductModal">
                        キャンセル
                      </v-btn>
                      <v-spacer></v-spacer>
                      <v-btn
                        color="primary"
                        text
                        @click="addProduct(), closeAddProductModal()"
                      >
                        追加する
                      </v-btn>
                    </v-card-actions>
                  </v-card>
                </v-dialog>
              </template>
            </v-combobox>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <v-dialog
      v-if="isEditing && modalDeleteProduct"
      v-model="modalDeleteProduct"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          製品を削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
          <p>削除するデータ</p>
          製品名:
          {{ products[selectedProductIndex].name }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="gray" text @click="closeDeleteProductModal">
            キャンセル
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="deleteProduct(), closeDeleteProductModal()"
          >
            削除する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { computed, onMounted, PropType, ref } from 'vue';
import { cloneDeep } from 'lodash';

import { readHasAdminAccess } from '@/store/main/getters';
import { StatusId } from '@/lib/enum';
import { hasNoNullTextItem } from '@/lib/rule';
import { formatToDate } from '@/lib/formatter';
import store from '@/store';

export interface SdsProduct {
  id: number;
  name: string;
  sds_id: string;
  sds_section2_label: {
    id: number;
    sds_id: string;
    sds_product_id: number;
    bomb: boolean;
    fire: boolean;
    fire_circle: boolean;
    gas: boolean;
    toxic: boolean;
    corrosion: boolean;
    exclamation: boolean;
    health: boolean;
    environment: boolean;
    signal_words: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
  sds_section2_ghs: {
    id: number;
    sds_id: string;
    sds_product_id: number;
    explosives: string;
    flammableGases: string;
    aerosols: string;
    oxidizingGases: string;
    gasesUnderPressure: string;
    flammableLiquids: string;
    flammableSolids: string;
    selfReactive: string;
    pyrophoricLiquids: string;
    pyrophoricSolids: string;
    selfHeating: string;
    substancesAndMixtures: string;
    oxidizingLiquids: string;
    oxidizingSolids: string;
    organicPeroxides: string;
    corrosiveToMetals: string;
    desensitizedExplosives: string;
    acuteToxicityOral: string;
    acuteToxicityDermal: string;
    acuteToxicityInhalationGases: string;
    acuteToxicityInhalationVapours: string;
    acuteToxicityInhalationDusts: string;
    acuteToxicityInhalationMists: string;
    skinCorrosionIrritation: string;
    seriousEyeDamageIrritation: string;
    respiratorySensitization: string;
    skinSensitization: string;
    germCellMutagenicity: string;
    carcinogenicity: string;
    aspirationHazard: string;
    hazardousToTheAquaticEnvironmentAcute: string;
    hazardousToTheAquaticEnvironmentLongTerm: string;
    hazardousToTheOzoneLayer: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  };
  sds_section2_ghs_reproductive_toxicities: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    text: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section2_ghs_toxicity_single_exposures: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    text: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section2_ghs_toxicity_repeated_exposures: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    text: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section3_list: Array<{
    id: number;
    material_name: string;
    concentration: string;
    encs_number: string;
    ishl_number: string;
    concentration_inequarity_sign_min: string;
    concentration_inequarity_sign_max: string;
    concentration_unit: string;
    concentration_min: number | null;
    concentration_max: number | null;
    sds_id: string;
    sds_product_id: number;
    sds_section3_cas_list: Array<{
      id: number;
      cas_number: string;
      sds_id: string;
      sds_section3_id: number;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section1_manufacturers: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    name: string;
    address: string;
    phone: string;
    email: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section1_importers: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    name: string;
    address: string;
    phone: string;
    email: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_acgih_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category: string;
    ppm: number;
    amount: number;
    concentration_unit: string;
    amount_unit: string;
    other: string;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_acgih_id: number;
      material_name: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_acgih_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_jsoh_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category_concentration: string;
    category_dust: string;
    category_dust_respirable: string;
    ppm: number;
    amount: number;
    concentration_unit: string;
    amount_unit: string;
    other: string;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_jsoh_id: number;
      material_name: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_jsoh_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_dnel_dmel_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category_user: string;
    category_term: string;
    category_dust_route: string;
    category_measurement: string;
    ppm: number;
    amount: number;
    concentration_unit: string;
    amount_unit: string;
    other: string;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_dnel_dmel_id: number;
      material_name: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section8_dnel_dmel_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section15_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    law: string;
    regulation1: string;
    regulation2: string;
    regulation3: string;
    regulation4: string;
    regulation5: string;
    applicable: boolean;
    material_list: Array<{
      id: number;
      sds_id: string;
      sds_section15_id: number;
      material_name: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
      cas_list: Array<{
        id: number;
        sds_id: string;
        sds_section15_material_id: number;
        cas_number: string;
        created_at: string;
        updated_at: string;
        deleted_at: string | null;
      }>;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section9_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    condition: string;
    flash_point: string;
    physical_condition: string;
    form: string;
    measurement_method: string;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface FormItem {
  text: string;
  value: number;
}

const props = defineProps({
  productFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  statusList: {
    type: Array as PropType<Array<FormItem>>,
    default: () => [],
  },
  statusId: {
    type: Number,
    default: null,
  },
  createdAt: {
    type: String,
    default: null,
  },
  publishedAt: {
    type: String,
    default: null,
  },
  revisedAt: {
    type: String,
    default: null,
  },
  note: {
    type: String,
    default: '',
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  productIndex: {
    type: Number,
    default: 0,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
  },
});

const selectedProductIndex = ref<number>(0);
const selectedItem = computed((): FormItem => {
  if (props.productFormItems.length == 0) {
    return { text: '', value: 0 };
  }
  return props.productFormItems[props.productIndex];
});
const isValid = ref<boolean>(false);
const form = ref<any | null>(null);
const modalPublishedAt = ref<boolean>(false);
const modalRevisedAt = ref<boolean>(false);
const modalAddProduct = ref<boolean>(false);
const modalDeleteProduct = ref<boolean>(false);

const closeDatePicker = (): void => {
  modalPublishedAt.value = false;
  modalRevisedAt.value = false;
};

const openAddProductModal = (): void => {
  modalAddProduct.value = true;
};

const closeAddProductModal = (): void => {
  modalAddProduct.value = false;
};

const openDeleteProductModal = (): void => {
  modalDeleteProduct.value = true;
};

const closeDeleteProductModal = (): void => {
  modalDeleteProduct.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:publishedAt', data: string | null): void;
  (e: 'update:revisedAt', data: string | null): void;
  (e: 'update:statusId', data: Object): void;
  (e: 'update:note', data: Object): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
  (e: 'update:productIndex', data: number): void;
  (e: 'update:productFormItems', data: Array<FormItem>): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updatePublishedAt = (e: string | null) => {
  emits('update:publishedAt', e);
};

const updateRevisedAt = (e: string | null) => {
  emits('update:revisedAt', e);
};

const updateStatusId = (e: string) => {
  emits('update:statusId', e);
};

const updateNote = (e: string) => {
  emits('update:note', e);
};

const updateProductIndex = (e: FormItem) => {
  emits('update:productIndex', e.value);
};

const addProduct = (): void => {
  const updatedData = [...props.products];

  // 今表示しているデータをコピーして追加する
  // cloneDeep以外でコピーしてしまうと参照渡しになってしまう
  if (props.products.length != 0) {
    const copy = cloneDeep(props.products[props.productIndex]);
    copy.id = 0;
    copy.name = '追加された製品';
    copy.sds_section2_ghs.id = 0;
    copy.sds_section2_ghs.sds_product_id = 0;
    copy.sds_section2_label.id = 0;
    copy.sds_section2_label.sds_product_id = 0;
    for (const x of copy.sds_section1_manufacturers) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
    }
    for (const x of copy.sds_section1_importers) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
    }
    for (const x of copy.sds_section2_ghs_reproductive_toxicities) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
    }
    for (const x of copy.sds_section2_ghs_toxicity_single_exposures) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
    }
    for (const x of copy.sds_section2_ghs_toxicity_repeated_exposures) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
    }
    for (const x of copy.sds_section3_list) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
      for (const y of x.sds_section3_cas_list) {
        y.id = 0;
        y.sds_section3_id = 0;
        y.deleted_at = null;
      }
    }
    for (const x of copy.sds_section8_acgih_list) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
      for (const y of x.material_list) {
        y.id = 0;
        y.sds_section8_acgih_id = 0;
        y.deleted_at = null;
        for (const z of y.cas_list) {
          z.id = 0;
          z.sds_section8_acgih_material_id = 0;
          z.deleted_at = null;
        }
      }
    }
    for (const x of copy.sds_section8_jsoh_list) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
      for (const y of x.material_list) {
        y.id = 0;
        y.sds_section8_jsoh_id = 0;
        y.deleted_at = null;
        for (const z of y.cas_list) {
          z.id = 0;
          z.sds_section8_jsoh_material_id = 0;
          z.deleted_at = null;
        }
      }
    }
    for (const x of copy.sds_section8_dnel_dmel_list) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
      for (const y of x.material_list) {
        y.id = 0;
        y.sds_section8_dnel_dmel_id = 0;
        y.deleted_at = null;
        for (const z of y.cas_list) {
          z.id = 0;
          z.sds_section8_dnel_dmel_material_id = 0;
          z.deleted_at = null;
        }
      }
    }
    for (const x of copy.sds_section9_list) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
    }
    for (const x of copy.sds_section15_list) {
      x.id = 0;
      x.sds_product_id = 0;
      x.deleted_at = null;
      for (const y of x.material_list) {
        y.id = 0;
        y.sds_section15_id = 0;
        y.deleted_at = null;
        for (const z of y.cas_list) {
          z.id = 0;
          z.sds_section15_material_id = 0;
          z.deleted_at = null;
        }
      }
    }

    updatedData.push(copy);
  } else {
    updatedData.push({
      id: 0,
      name: '追加された製品',
      sds_id: '',
      sds_section2_label: {
        id: 0,
        sds_id: '',
        sds_product_id: 0,
        bomb: false,
        fire: false,
        fire_circle: false,
        gas: false,
        toxic: false,
        corrosion: false,
        exclamation: false,
        health: false,
        environment: false,
        signal_words: 'なし',
        created_at: '2022-10-03T06:40:48.580289',
        updated_at: '2022-10-03T06:40:48.580289',
        deleted_at: null,
      },
      sds_section2_ghs: {
        id: 0,
        sds_id: '',
        sds_product_id: 0,
        explosives: '-',
        flammableGases: '-',
        aerosols: '-',
        oxidizingGases: '-',
        gasesUnderPressure: '-',
        flammableLiquids: '-',
        flammableSolids: '-',
        selfReactive: '-',
        pyrophoricLiquids: '-',
        pyrophoricSolids: '-',
        selfHeating: '-',
        substancesAndMixtures: '-',
        oxidizingLiquids: '-',
        oxidizingSolids: '-',
        organicPeroxides: '-',
        corrosiveToMetals: '-',
        desensitizedExplosives: '-',
        acuteToxicityOral: '-',
        acuteToxicityDermal: '-',
        acuteToxicityInhalationGases: '-',
        acuteToxicityInhalationVapours: '-',
        acuteToxicityInhalationDusts: '-',
        acuteToxicityInhalationMists: '-',
        skinCorrosionIrritation: '-',
        seriousEyeDamageIrritation: '-',
        respiratorySensitization: '-',
        skinSensitization: '-',
        germCellMutagenicity: '-',
        carcinogenicity: '-',
        aspirationHazard: '-',
        hazardousToTheAquaticEnvironmentAcute: '-',
        hazardousToTheAquaticEnvironmentLongTerm: '-',
        hazardousToTheOzoneLayer: '-',
        created_at: '',
        updated_at: '',
        deleted_at: null,
      },
      sds_section2_ghs_reproductive_toxicities: [],
      sds_section2_ghs_toxicity_single_exposures: [],
      sds_section2_ghs_toxicity_repeated_exposures: [],
      sds_section3_list: [],
      sds_section1_manufacturers: [],
      sds_section1_importers: [],
      sds_section9_list: [],
      sds_section8_dnel_dmel_list: [],
      sds_section8_jsoh_list: [],
      sds_section8_acgih_list: [],
      sds_section15_list: [],
      created_at: '',
      updated_at: '',
      deleted_at: null,
    });
  }

  emits('update:products', updatedData);

  const formItems = updatedData.map((x, idx) => {
    return {
      text: x.name,
      value: idx,
      disabled: !!x.deleted_at,
    };
  });
  emits('update:productFormItems', formItems);
};

const deleteProduct = (): void => {
  const updatedData = [...props.products];
  updatedData[selectedProductIndex.value].deleted_at =
    DateTime.local().toString();
  updatedData[selectedProductIndex.value].sds_section2_ghs.deleted_at =
    DateTime.local().toString();
  updatedData[selectedProductIndex.value].sds_section2_label.deleted_at =
    DateTime.local().toString();
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section1_manufacturers) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section1_importers) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section2_ghs_reproductive_toxicities) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section2_ghs_toxicity_single_exposures) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section2_ghs_toxicity_repeated_exposures) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section3_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.sds_section3_cas_list) {
      y.deleted_at = DateTime.local().toString();
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_acgih_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.material_list) {
      y.deleted_at = DateTime.local().toString();
      for (const z of y.cas_list) {
        z.deleted_at = DateTime.local().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_jsoh_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.material_list) {
      y.deleted_at = DateTime.local().toString();
      for (const z of y.cas_list) {
        z.deleted_at = DateTime.local().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value]
    .sds_section8_dnel_dmel_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.material_list) {
      y.deleted_at = DateTime.local().toString();
      for (const z of y.cas_list) {
        z.deleted_at = DateTime.local().toString();
      }
    }
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section9_list) {
    x.deleted_at = DateTime.local().toString();
  }
  for (const x of updatedData[selectedProductIndex.value].sds_section15_list) {
    x.deleted_at = DateTime.local().toString();
    for (const y of x.material_list) {
      y.deleted_at = DateTime.local().toString();
      for (const z of y.cas_list) {
        z.deleted_at = DateTime.local().toString();
      }
    }
  }
  emits('update:products', updatedData);

  const formItems = updatedData.map((x, idx) => {
    return {
      text: x.name,
      value: idx,
      disabled: !!x.deleted_at,
    };
  });

  emits('update:productFormItems', formItems);
};

const updateProductName = (e: string, index: number) => {
  if (!props.products.length) {
    return;
  }
  const updatedData = [...props.products];
  updatedData[index].name = e;
  emits('update:products', updatedData);

  const formItems = updatedData.map((x, idx) => {
    return {
      text: x.name,
      value: idx,
      disabled: !!x.deleted_at,
    };
  });
  emits('update:productFormItems', formItems);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
