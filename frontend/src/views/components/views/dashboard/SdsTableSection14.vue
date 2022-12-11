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
            v-if="key == '21'"
            :value="value.text"
            @input="updateUnNumber($event)"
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
  (e: 'update:unNumber', data: Object): void;
}>();

const updateUnNumber = (e: string) => {
  emits('update:unNumber', e);
};
</script>
