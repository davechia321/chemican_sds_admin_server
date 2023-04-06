<template>
  <v-menu offset-y absolute>
    <template v-slot:activator="{ attrs, on }">
      <v-btn icon v-on="on" v-bind="attrs">
        <v-icon>mdi-cog-outline</v-icon>
      </v-btn>
    </template>
    <v-list>
      <v-list-item
        v-for="(page, idx) in pages"
        :key="idx"
        :to="page.to"
        :exact="page.exact"
        :disabled="page.disabled"
      >
        <v-list-item-title>{{ page.title }}</v-list-item-title>
      </v-list-item>
      <v-list-item link>
        <v-list-item-title @click="$emit('logout')"
          >ログアウト</v-list-item-title
        >
      </v-list-item>
    </v-list>
  </v-menu>
</template>

<script setup lang="ts">
const pages = [
  {
    title: '契約中のプラン',
    to: { name: 'companyPlan' },
    exact: true,
    disabled: true,
  },
  {
    title: '企業ページ',
    to: { name: 'company' },
    exact: true,
    disabled: false,
  },
  {
    title: 'ホワイトリストIP一覧',
    to: { name: 'companyWhitelistIps' },
    exact: true,
    disabled: false,
  },
  {
    title: 'ユーザー一覧',
    to: { name: 'companyUsers' },
    exact: true,
    disabled: false,
  },
  {
    title: 'ユーザーページ',
    to: { name: 'user' },
    exact: true,
    disabled: false,
  },
];
</script>

<style lang="scss" scoped></style>
