<template>
  <v-menu offset-y absolute>
    <template v-slot:activator="{ attrs, on }">
      <v-btn icon v-on="on" v-bind="attrs">
        <v-icon>mdi-cog-outline</v-icon>
      </v-btn>
    </template>
    <v-list>
      <v-list-item link>
        <v-list-item-title @click="$emit('logout')"
          >ログアウト</v-list-item-title
        >
      </v-list-item>
    </v-list>
  </v-menu>
</template>

<script setup lang="ts"></script>

<style lang="scss" scoped></style>
