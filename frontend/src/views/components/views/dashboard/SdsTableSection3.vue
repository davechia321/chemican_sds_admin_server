<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key) in data">
        <td class="content-item-title col-4" v-if="key == '9'">化学物質名</td>
        <td class="content-item-title col-4" v-else-if="key == '10'">
          化審法番号
        </td>
        <td class="content-item-title col-4" v-else-if="key == '11'">
          CAS番号
        </td>
        <td class="content-item-title col-4" v-else-if="key == '12'">
          含有割合
        </td>
        <td class="content-item-title col-4" v-else>
          {{ data.key }}
        </td>
        <td>
          <div>{{ value.text }}</div>
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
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
</script>
