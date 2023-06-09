<template>
  <v-form v-model="isValid" @input="updateIsValid" ref="form">
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">関連する成分及びCAS番号</td>
          <td>
            <v-row v-for="(material, i) in section8JSOH.material_list">
              <v-col
                cols="1"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn fab color="error" x-small @click="deleteMaterial(i)">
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
                  :rules="[required]"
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
                  :rules="[isNumberAndAlphabetsAndHyphenArray]"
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
              :rules="[required]"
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
              :rules="[required]"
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
            <v-btn fab color="error" x-small @click="deleteData">
              <v-icon> mdi-minus </v-icon>
            </v-btn>
          </td>
          <td class="content-item-title col-4">吸引性区分</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section8JSOHCategoryDustRespirableList"
              :value="section8JSOH.category_dust_respirable"
              @change="updateCategoryDustRespirable"
              :rules="[required]"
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
            <v-combobox
              :rules="[required]"
              :items="textFormList"
              :value="section8JSOH.ppm"
              @change="updatePpm"
              hide-selected
              name="ppm"
              label="ppm"
              type="text"
              chips
              :readonly="!isEditing"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">mg/m3</td>
          <td>
            <v-combobox
              :rules="[required]"
              :items="textFormList"
              :value="section8JSOH.amount"
              @change="updateAmount"
              hide-selected
              name="amount"
              label="mg/m3"
              type="text"
              chips
              :readonly="!isEditing"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">その他</td>
          <td>
            <v-combobox
              :rules="[required]"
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
  </v-form>
</template>

<script setup lang="ts">
import { PropType, ref, onMounted, onUpdated } from 'vue';
import { uniqBy } from 'lodash';

import { FormItem } from '@/interfaces/lib/model';
import { textFormList } from '@/lib/formItem';
import { required, isNumberAndAlphabetsAndHyphenArray } from '@/lib/rule';
import {
  section8JSOHCategoryConcentrationList,
  section8JSOHCategoryDustList,
  section8JSOHCategoryDustRespirableList,
} from '@/lib/formItem';

export interface SdsSection8JSOH {
  id: number;
  sds_id: string;
  sds_product_id: number;
  category_concentration: string;
  category_dust: string;
  category_dust_respirable: string;
  ppm: string;
  amount: string;
  other: string;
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
});

const form = ref<any | null>(null);
const isValid = ref<boolean>(false);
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
        sds_section8_jsoh_material_id: '',
        cas_number: cas,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    } else if (cas?.text) {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section8_jsoh_material_id: '',
        cas_number: cas.text,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    } else {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section8_jsoh_material_id: '',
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
    sds_section8_jsoh_id: '',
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

  data.material_list.splice(i, 1);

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

const updatePpm = (e: null | string | FormItem) => {
  const data = { ...props.section8JSOH };
  if (e == null) {
    data.ppm = '-';
  } else if (typeof e == 'string') {
    data.ppm = e;
  } else if (e?.text) {
    data.ppm = e.text;
  } else {
    data.ppm = '-';
  }

  emits('update:section8JSOH', data);
};

const updateAmount = (e: null | string | FormItem) => {
  const data = { ...props.section8JSOH };
  if (e == null) {
    data.amount = '-';
  } else if (typeof e == 'string') {
    data.amount = e;
  } else if (e?.text) {
    data.amount = e.text;
  } else {
    data.amount = '-';
  }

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

const deleteData = (): void => {
  emits('deleteData');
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
