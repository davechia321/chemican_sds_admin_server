<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="content-item-title col-4">UN番号</td>
        <td v-if="!isEditing">
          <div>{{ unNumber }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="unNumber"
            @input="updateUnNumber"
            name="name"
            label="UN番号"
            type="text"
            :hint="hint"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
defineProps({
  unNumber: {
    type: String,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const hint = '|(半角バーティカルバー)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:unNumber', data: string): void;
}>();

const updateUnNumber = (e: string) => {
  emits('update:unNumber', e);
};
</script>
