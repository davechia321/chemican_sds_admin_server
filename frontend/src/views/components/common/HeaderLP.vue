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
      text
      :small="!$vuetify.breakpoint.mdAndUp"
      color="cancel"
      class="mx-1"
      to="/#top_feature"
      >特徴</v-btn
    >
    <v-btn
      text
      :small="!$vuetify.breakpoint.mdAndUp"
      color="cancel"
      class="mx-1"
      to="/#top_price"
      >料金</v-btn
    >
    <v-btn
      outlined
      :small="!$vuetify.breakpoint.mdAndUp"
      color="primary"
      class="mx-1"
      @click="$router.push({ name: 'login' })"
      >ログイン</v-btn
    >
    <v-btn
      color="primary"
      depressed
      :small="!$vuetify.breakpoint.mdAndUp"
      @click="$router.push({ name: 'signUp' })"
      style="
        background: linear-gradient(79.69deg, #047857 -0.64%, #5ad7fe 107.84%);
      "
      >ケミカンSDS-OCRを始める</v-btn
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
