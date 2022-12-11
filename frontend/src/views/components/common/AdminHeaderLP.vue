<template>
  <v-app-bar clipped-left app flat outlined color="white">
    <router-link v-if="$vuetify.breakpoint.mdAndUp" to="/">
      <v-img
        src="/img/icons/logo_horizon_color.svg"
        position="left"
        height="70%"
        contain
      />
    </router-link>
    <router-link v-else to="/">
      <img src="/img/icons/logo_icon_color.svg" />
    </router-link>
    <v-spacer />
    <v-btn
      outlined
      :small="!$vuetify.breakpoint.mdAndUp"
      color="primary"
      class="mx-1"
      @click="$router.push({ name: 'admin-login' })"
      >ログイン</v-btn
    >
  </v-app-bar>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';

@Component({
  components: {
    BaseButtonSubmit,
  },
})
export default class Login extends Vue {}
</script>

<style></style>
