<template>
  <v-main>
    <AdminAppBar @logout="logout"></AdminAppBar>
    <div class="main-container">
      <div>
        <router-view></router-view>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { dispatchAdminLogOut } from '@/store/main/actionsAdmin';
import { store } from '@/store/index';
import AdminAppBar from '@/views/components/views/dashboard/AdminAppBar.vue';

const logout = async (): Promise<void> => {
  await dispatchAdminLogOut(store);
};
</script>

<style lang="scss" scoped></style>
