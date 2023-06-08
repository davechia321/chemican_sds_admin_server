<template>
  <v-main>
    <AdminAppBar @logout="logout"></AdminAppBar>
    <div class="main-container">
      <div>
        <router-view></router-view>
      </div>
      <div id="zendesk-chat"></div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { store } from '@/store/index';
import { dispatchAdminLogOut } from '@/store/main/actionsAdmin';
import AdminAppBar from '@/views/components/views/dashboard/AdminAppBar.vue';
import { onMounted } from 'vue';
const logout = async (): Promise<void> => {
  await dispatchAdminLogOut(store);
};

// ページを開いたらウィジェットを追加
onMounted(async () => {
    let zendeskScript = document.createElement('script')
    zendeskScript.setAttribute('id', 'ze-snippet')
    zendeskScript.src = 'https://static.zdassets.com/ekr/snippet.js?key=8a4b02b8-4e15-4894-9715-167f78594dd1'
    document.body.appendChild(zendeskScript)
});
</script>

<style lang="scss" scoped></style>
