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
              persistent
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
              persistent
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
            >
              <template v-slot:no-data>
                <v-list-item
                  v-if="isEditing && !productFormItems.length"
                  ripple
                  style="cursor: pointer"
                  @mousedown.prevent
                  @click="addProduct"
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
              <template v-slot:prepend-item>
                <v-list-item
                  v-if="isEditing && productFormItems.length"
                  ripple
                  @mousedown.prevent
                  @click="addProduct"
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
                <v-divider class="mt-2"></v-divider>
              </template>

              <template v-slot:item="vSelectActivator">
                <v-list-item
                  v-on="vSelectActivator.on"
                  v-bind="vSelectActivator.attrs"
                  #default="{ active }"
                >
                  <v-list-item-content>
                    <v-list-item-title>
                      <v-row no-gutters align="center">
                        <span>{{ vSelectActivator.item.text }}</span>
                        <v-spacer></v-spacer>
                        <v-tooltip top v-if="isEditing">
                          <template v-slot:activator="tooltipActivator">
                            <v-icon
                              color="red"
                              @click.stop.prevent="
                                deleteProduct(vSelectActivator.item.value)
                              "
                              v-on="tooltipActivator.on"
                              v-bind="tooltipActivator.attr"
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
                <v-tooltip bottom v-if="isEditing">
                  <template v-slot:activator="{ on, attrs }">
                    <v-icon
                      v-on="on"
                      v-bind="attrs"
                      @click="addProduct"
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
            </v-combobox>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </v-form>
</template>

<script setup lang="ts">
import { computed, onMounted, PropType, ref } from 'vue';
import { cloneDeep } from 'lodash';

import { readHasAdminAccess } from '@/store/main/getters';
import { StatusId } from '@/lib/enum';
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
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
  sds_section8_acgih_list: Array<{
    id: number;
    sds_id: string;
    sds_product_id: number;
    category: string;
    ppm: string;
    amount: string;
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
    ppm: string;
    amount: string;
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
    ppm: string;
    amount: string;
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

const closeDatePicker = (): void => {
  modalPublishedAt.value = false;
  modalRevisedAt.value = false;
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
    };
  });
  emits('update:productFormItems', formItems);
};

const deleteProduct = (index: number): void => {
  if (props.productIndex == 0 && index == 0) {
    emits('update:productIndex', 0);
  } else if (props.productIndex >= index) {
    emits('update:productIndex', props.productIndex - 1);
  }

  const updatedData = [...props.products];
  updatedData.splice(index, 1);
  emits('update:products', updatedData);

  const formItems = updatedData.map((x, idx) => {
    return {
      text: x.name,
      value: idx,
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
