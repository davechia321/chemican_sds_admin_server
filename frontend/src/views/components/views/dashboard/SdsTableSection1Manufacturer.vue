<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key, i) in data">
        <td class="col-1" v-if="isEditing && key == '2' && length >= 2">
          <v-btn fab color="error" x-small @click="deleteData">
            <v-icon> mdi-minus </v-icon>
          </v-btn>
        </td>
        <td class="col-1" v-else-if="isEditing"></td>

        <td class="content-item-title col-4">
          {{ LABEL_DICT[value.label] }}
        </td>
        <td v-if="!isEditing">
          <div>{{ value.text }}</div>
        </td>
        <td v-else>
          <v-text-field
            v-if="key == '1'"
            :value="value.text"
            @input="updateName($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
          <v-text-field
            v-if="key == '2'"
            :value="value.text"
            @input="updateAddress($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
          <v-text-field
            v-if="key == '3'"
            :value="value.text"
            @input="updatePhone($event)"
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
    default: {
      '1': {
        text: 'Bocchi Laboratories',
        label: '1_Manufacturer_Supplier_name',
        section: 1,
        char_range: [
          0.250164206511055, 0.23072922831833964, 0.3169289133907144,
          0.23072922831833964,
        ],
      },
      '2': {
        text: '26421 Ruether Avenue Santa Clarita, CA 91350',
        label: '2_Manufacturer_Supplier_address',
        section: 1,
        char_range: [
          0.24859803642322814, 0.24875956833964646, 0.36588257434321386,
          0.26179365678267047,
        ],
      },
      '3': {
        text: '661-252-3807',
        label: '3_Manufacturer_Supplier_phone_number',
        section: 1,
        char_range: [
          0.2736985325034148, 0.27845656269728536, 0.2736985325034148,
          0.27845656269728536,
        ],
      },
    },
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
  (e: 'update:name', data: Object): void;
  (e: 'update:address', data: Object): void;
  (e: 'update:phone', data: Object): void;
  (e: 'deleteData'): void;
}>();

const updateName = (e: string) => {
  emits('update:name', e);
};
const updateAddress = (e: string) => {
  emits('update:address', e);
};
const updatePhone = (e: string) => {
  emits('update:phone', e);
};
const deleteData = (): void => {
  emits('deleteData');
};
</script>
