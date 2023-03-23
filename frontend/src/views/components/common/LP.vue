<template>
  <v-main>
    <HeaderLP />
    <router-view></router-view>
    <FooterLP />
  </v-main>
</template>

<script setup lang="ts">
import FooterLP from '@/views/components/common/FooterLP.vue';
import HeaderLP from '@/views/components/common/HeaderLP.vue';
</script>

<style lang="scss" scoped></style>
