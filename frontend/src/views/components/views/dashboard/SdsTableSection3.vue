<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">化学物質名</td>
        <td v-if="!isEditing">
          <div>{{ data.material_name }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.material_name"
            @input="updateMaterialName"
            name="materialName"
            label="化学物質名"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">含有割合・含有量・濃度</td>
        <td v-if="!isEditing">
          <div>{{ data.concentration }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.concentration"
            @input="updateConcentration"
            name="concentration"
            label="含有割合・含有量・濃度"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2">
          <v-btn fab color="error" x-small @click="deleteData">
            <v-icon> mdi-minus </v-icon>
          </v-btn>
        </td>
        <td class="content-item-title col-4">
          官報公示番号・官報公示番号（化審法）・化審法番号
        </td>
        <td v-if="!isEditing">
          <div>{{ data.encs_number }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.encs_number"
            @input="updateEncsNumber"
            name="encsNumber"
            label="官報公示番号・官報公示番号（化審法）・化審法番号"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">
          官報公示番号（安衛法番号）・安衛法番号
        </td>
        <td v-if="!isEditing">
          <div>{{ data.ishl_number }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.ishl_number"
            @input="updateIshlNumber"
            name="ishlNumber"
            label="官報公示番号（安衛法番号）・安衛法番号"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">CAS番号</td>
        <td v-if="!isEditing">
          <div>
            <v-chip
              label
              small
              v-for="key in bindCas(data.sds_section3_cas_list)"
              class="mx-1 my-1"
            >
              <strong>{{ key }}</strong>
            </v-chip>
          </div>
        </td>
        <td v-else>
          <v-combobox
            :value="bindCas(data.sds_section3_cas_list)"
            @input="updateCas($event)"
            name="cas"
            label="CAS番号"
            clearable
            chips
            deletable-chips
            multiple
            hint="1つのCAS番号を入力し終えたら、Enterを押して確定してください。"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { PropType } from 'vue';
export interface SdsSection3 {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  sds_id: string;
  sds_product_id: number;
  sds_section3_cas_list: Array<SdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3Cas {
  id: number;
  cas_number: string;
  sds_id: string;
  sds_section3_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  data: {
    type: Object as PropType<SdsSection3>,
    required: true,
    default: () => {},
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  length: {
    type: Number,
    default: 0,
  },
});

const emits = defineEmits<{
  (e: 'update:data', data: SdsSection3): void;
  (e: 'deleteData'): void;
}>();

const bindCas = (casList: Array<SdsSection3Cas>): Array<string> => {
  return casList.map((x: SdsSection3Cas) => {
    return x.cas_number;
  });
};

const updateMaterialName = (e: string) => {
  const data = { ...props.data };
  data.material_name = e;

  emits('update:data', data);
};

const updateConcentration = (e: string) => {
  const data = { ...props.data };
  data.concentration = e;

  emits('update:data', data);
};

const updateEncsNumber = (e: string) => {
  const data = { ...props.data };
  data.encs_number = e;

  emits('update:data', data);
};

const updateIshlNumber = (e: string) => {
  const data = { ...props.data };
  data.ishl_number = e;

  emits('update:data', data);
};

const updateCas = (e: Array<string>) => {
  const data = { ...props.data };
  const cas: Array<SdsSection3Cas> = e.map((text: string) => {
    return {
      id: 0,
      cas_number: text,
      sds_id: '',
      sds_section3_id: 0,
      created_at: '',
      updated_at: '',
      deleted_at: '',
      sds_section8_list: [],
      sds_section8_acgih_list: [],
      sds_section8_jsoh_list: [],
      sds_section8_dnel_dmel_list: [],
    };
  });
  data.sds_section3_cas_list = cas;
  emits('update:data', data);
};
const deleteData = (): void => {
  emits('deleteData');
};
</script>
