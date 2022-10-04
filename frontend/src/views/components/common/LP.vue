<template>
  <v-main>
    <HeaderLP />
    <router-view></router-view>
    <FooterLP />
  </v-main>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';
import HeaderLP from '@/views/components/common/HeaderLP.vue';
import FooterLP from '@/views/components/common/FooterLP.vue';

@Component({
  components: {
    HeaderLP,
    FooterLP,
  },
})
export default class Dashboard extends Vue {}
</script>

<style lang="scss" scoped></style>
