<template>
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
                @change="updateMaterialName($event, i)"
                name="material_name"
                label="成分名"
                type="text"
                hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                chips
              />
            </v-col>
            <v-col cols="5">
              <v-combobox
                :disabled="!isEditing || !material.material_name"
                :items="casFormItems"
                :value="convCasList(material.cas_list, i)"
                @change="updateCasNumber($event, i)"
                name="casNumber"
                label="CAS番号"
                type="text"
                hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                chips
                multiple
              />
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
        <td v-if="!isEditing">
          <div>{{ section8JSOH.category_concentration }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8JSOHCategoryConcentrationList"
            :value="section8JSOH.category_concentration"
            @change="updateCategoryConcentration"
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
        <td v-if="!isEditing">
          <div>{{ section8JSOH.category_dust }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8JSOHCategoryDustList"
            :value="section8JSOH.category_dust"
            @change="updateCategoryDust"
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
        <td v-if="!isEditing">
          <div>{{ section8JSOH.category_dust_respirable }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8JSOHCategoryDustRespirableList"
            :value="section8JSOH.category_dust_respirable"
            @change="updateCategoryDustRespirable"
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
        <td v-if="!isEditing">
          <div>{{ section8JSOH.ppm }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8JSOH.ppm"
            @input="updatePpm"
            name="ppm"
            label="ppm"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing"></td>
        <td class="content-item-title col-4">mg/m3</td>
        <td v-if="!isEditing">
          <div>{{ section8JSOH.amount }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8JSOH.amount"
            @input="updateAmount"
            name="amount"
            label="mg/m3"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing"></td>
        <td class="content-item-title col-4">その他</td>
        <td v-if="!isEditing">
          <div>{{ section8JSOH.other }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8JSOH.other"
            @input="updateOther"
            name="other"
            label="その他"
            type="text"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { FormItem } from '@/interfaces/lib/model';
import {
  section8JSOHCategoryConcentrationList,
  section8JSOHCategoryDustList,
  section8JSOHCategoryDustRespirableList,
} from '@/lib/formItem';
import { PropType, ref } from 'vue';

export interface SdsSection8JSOH {
  id: number;
  sds_id: string;
  sds_product_id: string;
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
    sds_section8_jsoh_id: string;
    material_name: string;
    cas_list: Array<{
      id: number;
      sds_id: string;
      sds_section8_jsoh_material_id: string;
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
  },
  casFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
  },
});

const convCasList = (casList: any, i: number): Array<FormItem | string> => {
  const list: Array<string> = casList.map((x) => {
    return x.cas_number;
  });
  return list;
};

const emits = defineEmits<{
  (e: 'update:section8JSOH', data: SdsSection8JSOH): void;
  (e: 'deleteData'): void;
}>();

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

  data.material_list.splice(i);

  emits('update:section8JSOH', data);
};

const updateCategoryConcentration = (e: string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (typeof e == 'string') {
    data.category_concentration = e;
  } else if (e?.text) {
    data.category_concentration = e.text;
  } else {
    data.category_concentration = '';
  }

  emits('update:section8JSOH', data);
};

const updateCategoryDust = (e: string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (typeof e == 'string') {
    data.category_dust = e;
  } else if (e?.text) {
    data.category_dust = e.text;
  } else {
    data.category_dust = '';
  }

  emits('update:section8JSOH', data);
};

const updateCategoryDustRespirable = (e: string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (typeof e == 'string') {
    data.category_dust_respirable = e;
  } else if (e?.text) {
    data.category_dust_respirable = e.text;
  } else {
    data.category_dust_respirable = '';
  }

  emits('update:section8JSOH', data);
};

const updatePpm = (e: string) => {
  const data = { ...props.section8JSOH };
  data.ppm = e;

  emits('update:section8JSOH', data);
};

const updateAmount = (e: string) => {
  const data = { ...props.section8JSOH };
  data.amount = e;

  emits('update:section8JSOH', data);
};

const updateOther = (e: string) => {
  const data = { ...props.section8JSOH };
  data.other = e;

  emits('update:section8JSOH', data);
};

const deleteData = (): void => {
  emits('deleteData');
};
</script>
