<template>
  <v-form v-model="isValid" @input="updateIsValid" ref="form">
    <v-simple-table class="pl-5 pr-5 pb-5" style="position: relative">
      <v-overlay absolute :value="!!section8JSOH.deleted_at" opacity="0.2"
        >削除するアイテム</v-overlay
      >
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">
            関連する成分及びCAS番号
            <v-avatar size="20" color="primary" style="color: white;">{{ index + 1 }}</v-avatar>
          </td>
          <td>
            <v-row
              v-for="(material, i) in section8JSOH.material_list"
              style="position: relative"
            >
              <v-overlay absolute :value="!!material.deleted_at" opacity="0.2"
                >削除するアイテム</v-overlay
              >
              <v-col
                cols="1"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="
                    updateSelectedMaterialIndex(i), openDeleteMaterialModal()
                  "
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :disabled="!isEditing"
                  :items="materialFormItems"
                  :value="material.material_name"
                  @change="
                    updateMaterialName($event, i), updateMaterialList($event)
                  "
                  :rules="[hasNoNullText, required]"
                  name="material_name"
                  label="成分名"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                >
                  <template v-slot:selection="comboboxActivator">
                    <v-tooltip bottom>
                      <template v-slot:activator="tooltipActivator">
                        <v-chip
                          v-bind="{
                            ...comboboxActivator.attrs,
                            ...tooltipActivator.attrs,
                          }"
                          v-on="tooltipActivator.on"
                        >
                          <span>
                            {{ comboboxActivator.item }}
                          </span>
                        </v-chip>
                      </template>
                      <span>{{ comboboxActivator.item }}</span>
                    </v-tooltip>
                  </template>
                </v-combobox>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :disabled="!isEditing || !material.material_name"
                  :items="casFormItems"
                  :value="convCasList(material.cas_list, i)"
                  @change="updateCasNumber($event, i), updateCasList($event)"
                  :rules="[hasNoNullTextArray, isNumberAndAlphabetsAndHyphenArray]"
                  name="casNumber"
                  label="CAS番号"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                  multiple
                >
                  <template v-slot:selection="comboboxActivator">
                    <v-tooltip bottom>
                      <template v-slot:activator="tooltipActivator">
                        <v-chip
                          v-bind="{
                            ...comboboxActivator.attrs,
                            ...tooltipActivator.attrs,
                          }"
                          v-on="tooltipActivator.on"
                          :close="isEditing"
                          @click:close="
                            comboboxActivator.parent.selectItem(
                              comboboxActivator.item
                            )
                          "
                        >
                          <span>
                            {{ comboboxActivator.item }}
                          </span>
                        </v-chip>
                      </template>
                      <span>{{ comboboxActivator.item }}</span>
                    </v-tooltip>
                  </template>
                </v-combobox>
              </v-col>
            </v-row>
            <v-row v-if="isEditing">
              <v-col cols="12" class="d-flex justify-center align-center">
                <v-btn fab color="primary" x-small @click="addMaterial">
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-col>
            </v-row>
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">区分</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section8JSOHCategoryConcentrationList"
              :value="section8JSOH.category_concentration"
              @change="updateCategoryConcentration"
              :rules="[hasNoNullText, required]"
              name="categoryConcentration"
              label="区分"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">粉塵の区分</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section8JSOHCategoryDustList"
              :value="section8JSOH.category_dust"
              @change="updateCategoryDust"
              :rules="[hasNoNullText, required]"
              name="categoryDust"
              label="粉塵の区分"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing">
            <v-dialog v-model="deleteSection8Modal" width="500">
              <template v-slot:activator="dialogActivator">
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="openDeleteSection8Modal"
                  v-on="dialogActivator.on"
                  v-bind="dialogActivator.attrs"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  第8章の成分情報のデータを削除しますか
                </v-card-title>

                <v-divider></v-divider>

                <v-card-text>
                  「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
                  <p>削除するデータ</p>
                  成分名及びCAS:
                  {{
                    section8JSOH.material_list
                      .map(
                        (x) =>
                          `${x.material_name}(${x.cas_list
                            .map((y) => y.cas_number)
                            .join(',')})`
                      )
                      .join(', ')
                  }}<br />
                  区分: {{ section8JSOH.category_concentration }}<br />
                  粉塵の区分: {{ section8JSOH.category_dust }}<br />
                  吸引性区分: {{ section8JSOH.category_dust_respirable }}<br />
                  ppm: {{ section8JSOH.ppm }}<br />
                  含有量: {{ section8JSOH.amount }}<br />
                </v-card-text>

                <v-card-actions>
                  <v-btn
                    color="error"
                    text
                    @click="deleteData(), closeDeleteSection8Modal()"
                  >
                    削除する
                  </v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="gray" text @click="closeDeleteSection8Modal()">
                    キャンセル
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
          </td>
          <td class="content-item-title col-4">吸引性区分</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section8JSOHCategoryDustRespirableList"
              :value="section8JSOH.category_dust_respirable"
              @change="updateCategoryDustRespirable"
              :rules="[hasNoNullText, required]"
              name="categoryDustRespirable"
              label="吸引性区分"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">ppm</td>
          <td>
            <v-row>
              <v-col cols="9">
                <v-text-field
                  :items="textFormList"
                  :value="section8JSOH.ppm"
                  :readonly="!isEditing"
                  @change="updatePpm"
                  hide-selected
                  name="ppm"
                  label="ppm"
                  type="number"
                  step="0.0001"
                  min="0"
                />
              </v-col>
              <v-col cols="3">
                <v-combobox
                  :rules="[hasNoNullText, required]"
                  :items="unitList"
                  :value="section8JSOH.concentration_unit"
                  @change="updateConcentrationUnit"
                  hide-selected
                  name="concentrationUnit"
                  label="単位"
                  type="text"
                  :readonly="!isEditing"
                />
              </v-col>
            </v-row>
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">mg/m3</td>
          <td>
            <v-row>
              <v-col cols="9">
                <v-text-field
                  :items="textFormList"
                  :value="section8JSOH.amount"
                  :readonly="!isEditing"
                  @change="updateAmount"
                  hide-selected
                  name="amount"
                  label="mg/m3"
                  type="number"
                  step="0.0001"
                  min="0"
                />
              </v-col>
              <v-col cols="3">
                <v-combobox
                  :rules="[hasNoNullText, required]"
                  :items="unitList"
                  :value="section8JSOH.amount_unit"
                  @change="updateAmountUnit"
                  hide-selected
                  name="amountUnit"
                  label="単位"
                  type="text"
                  :readonly="!isEditing"
                />
              </v-col>
            </v-row>
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">その他</td>
          <td>
            <v-combobox
              :rules="[hasNoNullText, required]"
              :items="textFormList"
              :value="section8JSOH.other"
              @change="updateOther"
              hide-selected
              name="other"
              label="その他"
              type="text"
              chips
              :readonly="!isEditing"
            />
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <v-dialog
      v-if="isEditing && deleteMaterialModal"
      v-model="deleteMaterialModal"
      width="500"
    >
      <template v-slot:activator="dialogActivator">
        <v-btn
          fab
          color="error"
          x-small
          @click="openDeleteMaterialModal"
          v-on="dialogActivator.on"
          v-bind="dialogActivator.attrs"
        >
          <v-icon> mdi-minus </v-icon>
        </v-btn>
      </template>

      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第8章の成分情報のデータを削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
          <p>削除するデータ</p>
          成分名:
          {{
            `${
              section8JSOH.material_list[selectedMaterialIndex].material_name
            }(${section8JSOH.material_list[selectedMaterialIndex].cas_list
              .map((x) => x.cas_number)
              .join(',')})`
          }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteMaterial(selectedMaterialIndex), closeDeleteMaterialModal()
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="gray" text @click="closeDeleteMaterialModal()">
            キャンセル
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { uniqBy } from 'lodash';
import { DateTime } from 'luxon';
import { PropType, onMounted, onUpdated, ref } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import {
section8JSOHCategoryConcentrationList,
section8JSOHCategoryDustList,
section8JSOHCategoryDustRespirableList, textFormList, unitList
} from '@/lib/formItem';
import { isNumberAndAlphabetsAndHyphenArray, required, hasNoNullText, hasNoNullTextArray } from '@/lib/rule';

export interface SdsSection8JSOH {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category_concentration: string;
  category_dust: string;
  category_dust_respirable: string;
  ppm: number;
  amount: number;
  other: string;
  concentration_unit: string;
  amount_unit: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<{
    id: number;
    sds_id: string;
    sds_section8_jsoh_id: number;
    material_name: string;
    cas_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_jsoh_material_id: number;
      cas_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
}

const props = defineProps({
  section8JSOH: {
    type: Object as PropType<SdsSection8JSOH>,
    required: true,
    default: () => {},
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  materialFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  casFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  index: {
    type: Number,
    required: true,
    default: 0,
  },
});

const form = ref<any | null>(null);
const isValid = ref<boolean>(false);
const deleteMaterialModal = ref<boolean>(false);
const deleteSection8Modal = ref<boolean>(false);
const selectedMaterialIndex = ref<number>(0);

const updateSelectedMaterialIndex = (index: number): void => {
  selectedMaterialIndex.value = index;
};

const openDeleteMaterialModal = (): void => {
  deleteMaterialModal.value = true;
};

const openDeleteSection8Modal = (): void => {
  deleteSection8Modal.value = true;
};

const closeDeleteMaterialModal = (): void => {
  deleteMaterialModal.value = false;
};

const closeDeleteSection8Modal = (): void => {
  deleteSection8Modal.value = false;
};

const convCasList = (casList: any, i: number): Array<FormItem | string> => {
  const list: Array<string> = casList.map((x) => {
    return x.cas_number;
  });
  return list;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:section8JSOH', data: SdsSection8JSOH): void;
  (e: 'update:materialFormItems', data: Array<FormItem>): void;
  (e: 'update:casFormItems', data: Array<FormItem>): void;
  (e: 'deleteData'): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateMaterialName = (e: string | FormItem, i: number) => {
  const data = { ...props.section8JSOH };

  if (typeof e == 'string') {
    data.material_list[i].material_name = e;
  } else if (e?.text) {
    data.material_list[i].material_name = e.text;
  } else {
    data.material_list[i].material_name = '';
  }

  emits('update:section8JSOH', data);
};

const updateMaterialList = (e: null | string | FormItem) => {
  const data = [...props.materialFormItems];
  if (typeof e == 'string') {
    data.push({
      text: e,
      value: e,
    });
  } else if (e?.text) {
    data.push({
      text: String(e.value),
      value: e.value,
    });
  }

  emits('update:materialFormItems', uniqBy(data, 'value'));
};

const updateCasNumber = (e: Array<string | FormItem>, i: number) => {
  const data = { ...props.section8JSOH };
  data.material_list[i].cas_list = [];

  for (const cas of e) {
    if (typeof cas == 'string') {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section8_jsoh_material_id: data.material_list[i].id,
        cas_number: cas,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    } else if (cas?.text) {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section8_jsoh_material_id: data.material_list[i].id,
        cas_number: cas.text,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    } else {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section8_jsoh_material_id: data.material_list[i].id,
        cas_number: cas.text,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    }
  }

  emits('update:section8JSOH', data);
};

const updateCasList = (e: Array<string | FormItem>) => {
  const data = [...props.casFormItems];

  for (const item of e) {
    if (typeof item == 'string') {
      data.push({
        text: item,
        value: item,
      });
    } else if (item.value) {
      data.push({
        text: String(item.value),
        value: item.value,
      });
    }
  }

  emits('update:casFormItems', uniqBy(data, 'value'));
};

const addMaterial = (): void => {
  const data = { ...props.section8JSOH };

  data.material_list.push({
    id: 0,
    sds_id: '',
    sds_section8_jsoh_id: data.id,
    material_name: '',
    cas_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });

  emits('update:section8JSOH', data);
};

const deleteMaterial = (i: number): void => {
  const data = { ...props.section8JSOH };

  const deleted_at = DateTime.local().toString();
  data.material_list[i].deleted_at = deleted_at;
  for (let j = 0; j < data.material_list[i].cas_list.length; j++) {
    data.material_list[i].cas_list[j].deleted_at = deleted_at;
  }

  emits('update:section8JSOH', data);
};
const updateCategoryConcentration = (e: null | string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (e == null) {
    data.category_concentration = '-';
  } else if (typeof e == 'string') {
    data.category_concentration = e;
  } else if (e?.text) {
    data.category_concentration = e.text;
  } else {
    data.category_concentration = '-';
  }

  emits('update:section8JSOH', data);
};

const updateCategoryDust = (e: null | string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (e == null) {
    data.category_dust = '-';
  } else if (typeof e == 'string') {
    data.category_dust = e;
  } else if (e?.text) {
    data.category_dust = e.text;
  } else {
    data.category_dust = '-';
  }

  emits('update:section8JSOH', data);
};

const updateCategoryDustRespirable = (e: null | string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (e == null) {
    data.category_dust_respirable = '-';
  } else if (typeof e == 'string') {
    data.category_dust_respirable = e;
  } else if (e?.text) {
    data.category_dust_respirable = e.text;
  } else {
    data.category_dust_respirable = '-';
  }

  emits('update:section8JSOH', data);
};

const updatePpm = (e: null | string) => {
  const data = { ...props.section8JSOH };
  data.ppm = Number(e ?? 0);

  emits('update:section8JSOH', data);
};

const updateAmount = (e: null | string) => {
  const data = { ...props.section8JSOH };
  data.amount = Number(e ?? 0);

  emits('update:section8JSOH', data);
};

const updateOther = (e: null | string | FormItem) => {
  const data = { ...props.section8JSOH };
  if (e == null) {
    data.other = '-';
  } else if (typeof e == 'string') {
    data.other = e;
  } else if (e?.text) {
    data.other = e.text;
  } else {
    data.other = '-';
  }

  emits('update:section8JSOH', data);
};

const updateConcentrationUnit = (e: null | string | FormItem) => {
  const data = { ...props.section8JSOH };
  // @ts-ignore
  data.concentration_unit = e?.value ?? '';

  emits('update:section8JSOH', data);
};

const updateAmountUnit = (e: null | string | FormItem) => {
  const data = { ...props.section8JSOH };
  // @ts-ignore
  data.amount_unit = e?.value ?? '';

  emits('update:section8JSOH', data);
};
const deleteData = (): void => {
  const data = { ...props.section8JSOH };

  const deleted_at = DateTime.local().toString();
  data.deleted_at = deleted_at;
  for (let i = 0; i < data.material_list.length; i++) {
    data.material_list[i].deleted_at = deleted_at;
    for (let j = 0; j < data.material_list[i].cas_list.length; j++) {
      data.material_list[i].cas_list[j].deleted_at = deleted_at;
    }
  }

  emits('update:section8JSOH', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

onUpdated((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
