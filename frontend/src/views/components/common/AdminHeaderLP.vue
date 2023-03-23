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

<script setup lang="ts"></script>

<style></style>
