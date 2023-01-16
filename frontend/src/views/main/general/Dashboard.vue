<template>
  <v-main>
    <AppBar
      :isExporting="isExporting"
      :exportDialog="exportDialog"
      @logout="logout"
      @exportToExcel="exportToExcel"
      @update:isExporting="updateIsExporting"
      @update:exportDialog="updateExportDialog"
    />
    <div class="main-container">
      <StatusBar></StatusBar>
      <div class="fill-height">
        <router-view></router-view>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import AppBar from '@/views/components/views/dashboard/AppBar.vue';
import StatusBar from '@/views/components/views/dashboard/StatusBar.vue';

defineProps({
  isExporting: {
    type: Boolean,
    default: false,
  },
  exportDialog: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'exportToExcel'): void;
  (e: 'update:isExporting', isExporting: boolean): void;
  (e: 'update:exportDialog', exportDialog: boolean): void;
  (e: 'logout'): void;
}>();

const logout = (): void => {
  emits('logout');
};

const exportToExcel = (): void => {
  emits('exportToExcel');
};

const updateIsExporting = (e: boolean): void => {
  emits('update:isExporting', e);
};

const updateExportDialog = (e: boolean): void => {
  emits('update:exportDialog', e);
};
</script>

<style lang="scss" scoped></style>
