<template>
  <div tabindex="-1" class="v-dialog__content v-dialog__content--active">
    <transition name="bottom-sheet-transition">
      <div
        class="v-dialog v-bottom-sheet v-dialog--active v-dialog--persistent sds-selected-bottom-sheet"
        v-if="selectedSds > 0"
      >
        <v-sheet class="sds-selected-bottom-sheet-child text-center">
          <div class="wrap-container d-flex align-center">
            <div class="sds-selected-bottom-sheet-message">
              {{ selectedSds }}件選択中
            </div>
            <v-btn
              elevation="0"
              class="ml-3"
              @click="download"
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
                    @delete="deleteSelectedSds(), closeModal()"
                    @deactivate="closeModal()"
                  />
                </template>
              </BaseFormCard>
            </v-dialog>
          </div>
        </v-sheet>
      </div>
    </transition>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import BaseCardAction from '@/views/components/base/BaseCardAction.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';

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

const emits = defineEmits<{
  (e: 'download'): void;
  (e: 'delete'): void;
}>();

const download = (): void => {
  emits('download');
};

const deleteSelectedSds = (): void => {
  emits('delete');
};

const dialog = ref<boolean>(false);

const closeModal = (): void => {
  dialog.value = false;
};
</script>
