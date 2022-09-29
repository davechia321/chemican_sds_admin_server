<template>
  <v-main>
    <HeaderLP />
    <div class="main-container">
      <div class="wrap-container">
        <router-view></router-view>
      </div>
    </div>
  </v-main>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';
import HeaderLP from '@/views/components/common/HeaderLP.vue';

@Component({
  components: {
    HeaderLP,
  },
})
export default class Dashboard extends Vue {}
</script>

<style lang="scss" scoped></style>
