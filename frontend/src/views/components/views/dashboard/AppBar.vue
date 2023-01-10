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
