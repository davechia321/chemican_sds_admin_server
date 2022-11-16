<template>
  <v-bottom-sheet
    :value="selectedSds > 0"
    persistent
    hide-overlay
    content-class="sds-selected-bottom-sheet"
  >
    <v-sheet class="sds-selected-bottom-sheet-child text-center">
      <div class="wrap-container d-flex align-center">
        <div class="sds-selected-bottom-sheet-message">
          {{ selectedSds }}件選択中
        </div>
        <v-btn
          elevation="0"
          class="ml-3"
          @click="$emit('download')"
          v-if="isDownloadable"
          >CSVダウンロード</v-btn
        >
        <v-dialog v-model="dialog" width="500">
          <template v-slot:activator="{ on, attrs }">
            <v-btn
              elevation="0"
              color="error"
              class="ml-3"
              v-bind="attrs"
              v-on="on"
            >
              削除
            </v-btn>
          </template>
          <BaseFormCard :header="`選択した${selectedSds}件を削除しますか?`">
            <template v-slot:content>
              <v-card-text class="mt-2">
                「実行する」をクリックすると、選択されたSDSファイルが削除されます。操作は取り消すことはできません。
              </v-card-text>
            </template>
            <template v-slot:action>
              <BaseCardAction
                isDeletable
                valid
                @delete="closeModal(), $emit('delete')"
                @deactivate="closeModal()"
              />
            </template>
          </BaseFormCard>
        </v-dialog>
      </div>
    </v-sheet>
  </v-bottom-sheet>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import BaseCardAction from '@/views/components/base/BaseCardAction.vue';

defineProps({
  selectedSds: {
    type: Number,
    default: 0,
  },
  isDownloadable: {
    type: Boolean,
    default: false,
    required: false,
  },
});

const dialog = ref<boolean>(false);

const closeModal = (): void => {
  dialog.value = false;
};
</script>
