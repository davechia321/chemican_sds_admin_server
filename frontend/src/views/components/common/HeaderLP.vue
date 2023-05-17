<template>
  <header class="general-header">
    <div class="general-header--wrap">
      <router-link to="/" class="general-header--logo"
        ><img
          src="/img/logo.min.svg"
          alt="ケミカン - SDSを正確にデータ化"
          width="190"
          height="56"
      /></router-link>
      <ul class="general-header--navi">
        <li>
          <router-link :to="{ name: 'top', hash: '#s03' }">機能</router-link>
        </li>
        <li>
          <router-link :to="{ name: 'top', hash: '#s05' }">価格</router-link>
        </li>
        <li>
          <a href="https://goodmoneyger.com/" target="_blank">運営会社</a>
        </li>
        <li>
          <router-link to="/login">ログイン</router-link>
        </li>
        <li>
          <router-link to="signup" class="button">無料で試してみる</router-link>
        </li>
      </ul>
    </div>
  </header>
</template>

<script setup lang="ts">
import { checkRevision } from '@/revision_check';
import { onMounted } from 'vue';

onMounted(async () => {
  const env = process.env.VUE_APP_ENV;
  if (env === 'production' || env === 'staging') {
    try {
      await checkRevision();
    } catch (error) {
      console.error('Error checking revision:', error);
    }
  }
});
</script>

<style></style>
