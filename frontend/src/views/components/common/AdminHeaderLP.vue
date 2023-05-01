<template>
  <header class="header">
    <div class="header--wrap">
      <router-link to="/" class="header--logo"
        ><img
          src="/img/logo.min.svg"
          alt="ケミカン - SDSを正確にデータ化"
          width="190"
          height="56"
      /></router-link>
      <ul class="header--navi">
        <li>
          <router-link to="/admin/login">ログイン</router-link>
        </li>
      </ul>
    </div>
  </header>
</template>

<script setup lang="ts"></script>

<style></style>
