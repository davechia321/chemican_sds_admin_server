<template>
  <v-app-bar app class="top-bar wrap-container">
    <div class="d-flex justify-start align-center">
      <div class="pr-md-9 mr-9">
        <router-link
          v-if="$vuetify.breakpoint.mdAndUp"
          :to="{ name: 'adminSdsBeforeStart' }"
        >
          <img
            src="/img/top/logo.min.svg"
            alt="ケミカン - SDSを正確にデータ化"
            width="150"
            height="44"
          />
        </router-link>
        <router-link v-else :to="{ name: 'adminSdsBeforeStart' }">
          <img
            src="/img/top/logo.min.svg"
            alt="ケミカン - SDSを正確にデータ化"
            width="150"
            height="44"
          />
        </router-link>
      </div>
      <v-tabs class="top-menu-tabs" color="#057857">
        <v-tab v-if="isAssistantAndMore" :to="{ name: 'adminSdsAssort' }"
          >再仕分けSDS</v-tab
        >
        <v-tab :to="{ name: 'adminSdsBeforeStart' }">作業前SDS</v-tab>
        <v-tab :to="{ name: 'adminSdsProcessing' }">作業中SDS</v-tab>
        <v-tab :to="{ name: 'adminSdsCompleted' }">完了済みSDS </v-tab>
        <v-tab
          v-if="isSupervisorAndMore"
          :to="{ name: 'adminSdsCrossCheckBeforeStart' }"
          >ダブルチェック前SDS</v-tab
        >
        <v-tab
          v-if="isSupervisorAndMore"
          :to="{ name: 'adminSdsCrossCheckProcessing' }"
          >ダブルチェック中SDS</v-tab
        >
        <v-tab
          v-if="isSupervisorAndMore"
          :to="{ name: 'adminSdsCrossCheckCompleted' }"
          >ダブルチェック完了SDS</v-tab
        >
        <v-tab v-if="isManagerAndMore" :to="{ name: 'adminSdsList' }"
          >SDS一覧</v-tab
        >
        <v-tab v-if="isAdmin" :to="{ name: 'adminUsers' }">ユーザー管理 </v-tab>
      </v-tabs>
    </div>

    <v-spacer></v-spacer>

    <AdminDashboardMenu v-on:logout="$emit('logout')" />
  </v-app-bar>
</template>

<script setup lang="ts">
import { computed } from 'vue';

import { RoleId } from '@/lib/enum';
import { store } from '@/store/index';
import { readUserProfile } from '@/store/main/getters';
import AdminDashboardMenu from '@/views/components/common/AdminDashboardMenu.vue';

import { checkRevision } from '@/revision_check';
import router from '@/router';
import { onMounted } from 'vue';

const isAdmin = computed((): boolean => {
  const roleId = readUserProfile(store)['role_id'];

  return roleId == RoleId.ADMIN.value;
});

const isAssistantAndMore = computed((): boolean => {
  const roleId = readUserProfile(store)['role_id'];

  return roleId >= RoleId.ASSISTANT.value;
});

const isSupervisorAndMore = computed((): boolean => {
  const roleId = readUserProfile(store)['role_id'];

  return roleId >= RoleId.SUPERVISOR.value;
});

const isManagerAndMore = computed((): boolean => {
  const roleId = readUserProfile(store)['role_id'];

  return roleId >= RoleId.MANAGER.value;
});

onMounted(async () => {
  const env = process.env.VUE_APP_ENV;
  if (env === 'production' || env === 'staging') {
    try {
      await checkRevision();
    } catch (error) {
      console.error('Error checking revision:', error);
      router.push({ name: 'admin-login' });
    }
  }
});
</script>
