<template>
  <v-main>
    <AdminHeaderLP />
    <router-view></router-view>
    <FooterLP />
  </v-main>
</template>

<script setup lang="ts">
import AdminHeaderLP from '@/views/components/common/AdminHeaderLP.vue';
import FooterLP from '@/views/components/common/FooterLP.vue';
</script>

<style lang="scss" scoped></style>
