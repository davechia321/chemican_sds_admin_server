<template>
  <v-main>
    <AdminAppBar @logout="logout"></AdminAppBar>
    <div class="main-container">
      <div class="fill-height">
        <router-view></router-view>
      </div>
    </div>
  </v-main>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { dispatchUserLogOut } from '@/store/main/actions';

import AdminAppBar from '@/views/components/views/dashboard/AdminAppBar.vue';
import StatusBar from '@/views/components/views/dashboard/StatusBar.vue';

@Component({
  components: {
    AdminAppBar,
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
