<template>
  <v-main>
    <AdminHeaderLP />
    <router-view></router-view>
    <FooterLP />
  </v-main>
</template>

<script lang="ts">
import AdminHeaderLP from '@/views/components/common/AdminHeaderLP.vue';
import FooterLP from '@/views/components/common/FooterLP.vue';
import { Component, Vue } from 'vue-property-decorator';

@Component({
  components: {
    AdminHeaderLP,
    FooterLP,
  },
})
export default class Dashboard extends Vue {}
</script>

<style lang="scss" scoped></style>
