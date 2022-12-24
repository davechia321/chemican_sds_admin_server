<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">外観</td>
        <td v-if="!isEditing">
          <div>{{ data.condition }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.condition"
            @input="updateAppearance"
            :hint="hint"
            name="appearance"
            label="外観"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">物理的状態</td>
        <td v-if="!isEditing">
          <div>{{ data.physical_condition }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.physical_condition"
            @input="updatePhysicalState"
            :hint="hint"
            name="physicalState"
            label="物理的状態"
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
        <td class="content-item-title col-4">形状・性状</td>
        <td v-if="!isEditing">
          <div>{{ data.form }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.form"
            @input="updateForm"
            :hint="hint"
            name="form"
            label="形状・性状"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">引火点</td>
        <td v-if="!isEditing">
          <div>{{ data.flash_point }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.flash_point"
            @input="updateFlashPoint"
            :hint="hint"
            name="flashPoint"
            label="引火点"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">計測方法・測定方法・方法</td>
        <td v-if="!isEditing">
          <div>{{ data.measurement_method }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="data.measurement_method"
            @input="updateMeasurementMethod"
            :hint="hint"
            name="measurementMethod"
            label="計測方法・測定方法・方法"
            type="text"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { PropType } from 'vue';

export interface SdsSection9 {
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
}

const props = defineProps({
  data: {
    type: Object as PropType<SdsSection9>,
    required: true,
    default: () => {},
  },
  length: {
    type: Number,
    default: 0,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const hint = '|(半角バーティカルバー)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:data', data: SdsSection9): void;
  (e: 'deleteData'): void;
}>();

const updateAppearance = (e: string) => {
  const data = { ...props.data };
  data.condition = e;

  emits('update:data', data);
};

const updatePhysicalState = (e: string) => {
  const data = { ...props.data };
  data.physical_condition = e;

  emits('update:data', data);
};

const updateForm = (e: string) => {
  const data = { ...props.data };
  data.form = e;

  emits('update:data', data);
};

const updateFlashPoint = (e: string) => {
  const data = { ...props.data };
  data.flash_point = e;

  emits('update:data', data);
};

const updateMeasurementMethod = (e: string) => {
  const data = { ...props.data };
  data.measurement_method = e;

  emits('update:data', data);
};

const deleteData = (): void => {
  emits('deleteData');
};
</script>
