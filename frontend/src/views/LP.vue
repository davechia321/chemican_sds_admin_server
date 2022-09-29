<template>
  <v-main>
    <HeaderLP />
    <div class="main-lp-container pb-10">
      <div class="wrap-container">
        <router-view></router-view>
      </div>
    </div>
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
