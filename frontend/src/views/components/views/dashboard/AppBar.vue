<template>
  <v-app-bar flat class="top-bar wrap-container">
    <div class="d-flex justify-start align-center">
      <div class="pr-md-9"><b>LOGO</b></div>
      <v-tabs class="top-menu-tabs" color="#057857">
        <v-tab to="/test/dashboard/sds-list">SDS一覧</v-tab>
        <v-tab to="/test/dashboard/processing-sds"
          >処理中SDS
          <v-chip class="tips">1756</v-chip>
        </v-tab>
        <v-tab to="/test/dashboard/sds-download">データダウンロード</v-tab>
        <v-tab>SDS登録</v-tab>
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

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import DashboardMenu from '@/views/components/common/DashboardMenu.vue';

@Component({
  components: {
    DashboardMenu,
  },
})
export default class AppBar extends Vue {}
</script>
