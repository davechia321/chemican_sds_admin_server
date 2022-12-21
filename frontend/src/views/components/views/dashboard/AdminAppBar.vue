<template>
  <v-app-bar flat class="top-bar wrap-container">
    <div class="d-flex justify-start align-center">
      <div class="pr-md-9"><b>LOGO</b></div>
      <v-tabs class="top-menu-tabs" color="#057857">
        <v-tab :to="{ name: 'adminSdsBeforeStart' }">作業前SDS</v-tab>
        <v-tab :to="{ name: 'adminSdsProcessing' }">作業中SDS</v-tab>
        <v-tab :to="{ name: 'adminSdsCompleted' }">完了済みSDS </v-tab>
      </v-tabs>
    </div>

    <v-spacer></v-spacer>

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
