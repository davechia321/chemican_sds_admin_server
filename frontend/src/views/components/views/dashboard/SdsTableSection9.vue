<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key) in data">
        <td class="content-item-title col-4">
          {{ LABEL_DICT[value.label] }}
        </td>
        <td v-if="!isEditing">
          <div>{{ value.text }}</div>
        </td>
        <td v-else>
          <v-text-field
            v-if="key == '19'"
            :value="value.text"
            @input="updateCondition($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '20'"
            :value="value.text"
            @input="updateFlashPoint($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '23'"
            :value="value.text"
            @input="updatePhysicalCondition($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '24'"
            :value="value.text"
            @input="updateForm($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
          <v-text-field
            v-if="key == '25'"
            :value="value.text"
            @input="updateMeasurementMethod($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
            :hint="hint"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { LABEL_DICT } from '@/lib/constant';

export interface DataItem {
  text: string;
  label: string;
  section: number;
  page: number;
  bbox: Array<number>;
}

defineProps({
  data: {
    type: Object,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const hint = '|(半角バーティカルバー)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:condition', data: Object): void;
  (e: 'update:flashPoint', data: Object): void;
  (e: 'update:physicalCondition', data: Object): void;
  (e: 'update:form', data: Object): void;
  (e: 'update:measurementMethod', data: Object): void;
}>();

const updateCondition = (e: string) => {
  emits('update:condition', e);
};

const updateFlashPoint = (e: string) => {
  emits('update:flashPoint', e);
};

const updatePhysicalCondition = (e: string) => {
  emits('update:physicalCondition', e);
};

const updateForm = (e: string) => {
  emits('update:form', e);
};

const updateMeasurementMethod = (e: string) => {
  emits('update:measurementMethod', e);
};
</script>
