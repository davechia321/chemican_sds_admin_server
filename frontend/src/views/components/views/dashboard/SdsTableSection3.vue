<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key, index) in data">
        <td class="content-item-title col-4">
          {{ LABEL_DICT[value.label] }}
        </td>
        <td v-if="!isEditing">
          <div>{{ value.text }}</div>
        </td>
        <td v-else>
          <v-text-field
            v-if="key == '9'"
            :value="value.text"
            @input="updateName($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
          <v-text-field
            v-if="key == '10'"
            :value="value.text"
            @input="updateCscl($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
          <v-text-field
            v-if="key == '11'"
            :value="value.text"
            @input="updateCas($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
          <v-text-field
            v-if="key == '12'"
            :value="value.text"
            @input="updatePercentage($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { LABEL_DICT } from '@/lib/constant';

export interface SdsDataDetail {
  text: string;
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

const emits = defineEmits<{
  (e: 'update:name', data: Object): void;
  (e: 'update:cscl', data: Object): void;
  (e: 'update:cas', data: Object): void;
  (e: 'update:percentage', data: Object): void;
}>();

const updateName = (e: string) => {
  emits('update:name', e);
};
const updateCscl = (e: string) => {
  emits('update:cscl', e);
};
const updateCas = (e: string) => {
  emits('update:cas', e);
};
const updatePercentage = (e: string) => {
  emits('update:percentage', e);
};
</script>
