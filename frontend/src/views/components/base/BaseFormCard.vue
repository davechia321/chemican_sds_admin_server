<template>
  <v-card outlined>
    <slot name="header">
      <v-card-title class="justify-center" style="background-color: #eeeeee">
        {{ header }}
      </v-card-title>
    </slot>
    <v-divider />
    <slot name="content"></slot>
    <slot name="action"></slot>
  </v-card>
</template>

<script setup lang="ts">
defineProps({
  header: {
    type: String,
    default: '',
  },
});
</script>
