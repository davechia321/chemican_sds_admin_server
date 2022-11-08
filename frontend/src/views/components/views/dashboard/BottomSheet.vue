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
        <v-btn elevation="0" class="ml-3">CSVダウンロード</v-btn>
        <v-btn elevation="0" color="error" class="ml-3">削除</v-btn>
      </div>
    </v-sheet>
  </v-bottom-sheet>
</template>

<script setup lang="ts">
defineProps({
  selectedSds: {
    type: Number,
    default: 0,
  },
});
</script>
