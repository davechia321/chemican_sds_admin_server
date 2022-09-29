<template>
  <v-app-bar clipped-left app flat outlined color="white">
    <v-btn text link to="/#">
      <v-img
        src="/img/icons/logo_horizon_color.svg"
        position="left"
        height="70%"
        contain
        to="/landing/login"
        v-if="$vuetify.breakpoint.smAndUp"
      />
    </v-btn>
    <v-spacer v-if="$vuetify.breakpoint.smAndUp" />
    <v-btn
      text
      :small="!$vuetify.breakpoint.smAndUp"
      color="cancel"
      class="mx-1"
      to="#"
      >特徴</v-btn
    >
    <v-btn
      text
      :small="!$vuetify.breakpoint.smAndUp"
      color="cancel"
      class="mx-1"
      to="#"
      >料金</v-btn
    >
    <v-btn
      outlined
      :small="!$vuetify.breakpoint.smAndUp"
      color="primary"
      class="mx-1"
      to="/landing/login"
      >ログイン</v-btn
    >
    <v-btn
      color="primary"
      depressed
      :small="!$vuetify.breakpoint.smAndUp"
      to="/landing/signup"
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
