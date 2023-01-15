<template>
  <v-app-bar flat class="top-bar wrap-container">
    <div class="d-flex justify-start align-center">
      <div class="pr-md-9">
        <router-link
          v-if="$vuetify.breakpoint.mdAndUp"
          :to="{ name: 'sdsList' }"
        >
          <v-img
            src="/img/icons/logo_horizon_color.svg"
            position="left"
            height="70%"
            contain
          />
        </router-link>
        <router-link v-else :to="{ name: 'sdsList' }">
          <img src="/img/icons/logo_icon_color.svg" />
        </router-link>
      </div>
      <v-tabs class="top-menu-tabs" color="#057857">
        <v-tab :to="{ name: 'sdsList' }">SDS一覧</v-tab>
        <v-tab :to="{ name: 'sdsProcessing' }"
          >処理中SDS
          <v-chip class="tips">1756</v-chip>
        </v-tab>
        <v-tab :to="{ name: 'sdsUpload' }">SDS登録</v-tab>
        <v-dialog :value="exportDialog" width="500" :retain-focus="false">
          <template v-slot:activator="dialogActivator">
            <v-tab
              v-on="{ ...dialogActivator.on }"
              v-bind="{ ...dialogActivator.attrs }"
              @click="openDialog"
            >
              エクスポート
            </v-tab>
          </template>

          <v-card :loading="isExporting">
            <template slot="progress">
              <v-progress-linear
                color="primary"
                height="10"
                indeterminate
              ></v-progress-linear>
            </template>
            <v-card-title class="text-h5 lighten-2">
              分析済みのデータをエクスポートしますか？
            </v-card-title>

            <v-card-text
              >「エクスポートする」をクリックすると、ご登録のメールアドレスにファイルダウンロードURLが記載されたメールが送信されます。</v-card-text
            >

            <v-divider></v-divider>

            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn
                color="cancel"
                text
                @click="closeDialog"
                :disabled="isExporting"
              >
                キャンセル
              </v-btn>
              <v-btn
                color="primary"
                text
                @click="exportToExcel"
                :disabled="isExporting"
              >
                エクスポートする
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
        <v-tab>使い方ガイド</v-tab>
        <v-tab class="v-tab-end">ヘルプ</v-tab>
      </v-tabs>
    </div>

    <v-spacer></v-spacer>

    <v-btn icon>
      <v-badge dot overlap class="bell-dot">
        <v-icon>mdi-bell-outline</v-icon>
      </v-badge>
    </v-btn>

    <DashboardMenu v-on:logout="$emit('logout')" />
  </v-app-bar>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import DashboardMenu from '@/views/components/common/DashboardMenu.vue';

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

const openDialog = (): void => {
  emits('update:exportDialog', true);
};

const closeDialog = (): void => {
  emits('update:exportDialog', false);
};

const emits = defineEmits<{
  (e: 'exportToExcel'): void;
  (e: 'update:exportDialog', exportDialog: boolean): void;
}>();

const exportToExcel = (): void => {
  emits('exportToExcel');

  return;
};
</script>
