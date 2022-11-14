<template>
  <div>
    <v-simple-table class="table-content">
      <thead>
        <tr>
          <th class="text-left"></th>
          <th class="text-left">ファイル名</th>
          <th class="text-left">サイズ</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="file in files" :key="file.name">
          <td>
            <v-icon @click.stop="$emit('showPdf', file)"
              >mdi-file-document-outline</v-icon
            >
          </td>
          <td>{{ file.name }}</td>
          <td @click="$emit('showPdf', file)">
            {{ formatByteToMB(file.size) }} MB
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </div>
</template>

<script setup lang="ts">
import { PropType } from 'vue';

import { formatByteToMB } from '@/lib/formatter';

export interface UploadFile {
  lastModified: number;
  lastModifiedDate: Object;
  name: string;
  size: number;
  type: string;
  webkitRelativePath: string;
}

const props = defineProps({
  files: {
    type: Array as PropType<Array<UploadFile>>,
    default: [],
  },
});
</script>
