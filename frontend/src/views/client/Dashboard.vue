<template>
  <v-main>
    <AppBar @logout="logout"></AppBar>
    <div class="main-container">
      <StatusBar></StatusBar>
      <div class="wrap-container">
        <router-view></router-view>
      </div>
    </div>
  </v-main>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { dispatchUserLogOut } from '@/store/main/actions';

import AppBar from '@/views/components/views/dashboard/AppBar.vue';
import StatusBar from '@/views/components/views/dashboard/StatusBar.vue';

@Component({
  components: {
    AppBar,
    StatusBar,
  },
})
export default class Dashboard extends Vue {
  public async logout() {
    await dispatchUserLogOut(this.$store);
  }
}
</script>

<style lang="scss" scoped></style>
