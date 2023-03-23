<template>
  <v-btn
    text
    @click="$emit('click')"
    :color="color"
    :loading="isLoading"
    width="100%"
  >
    {{ text }}
  </v-btn>
</template>

<script setup lang="ts">
defineProps({
  text: {
    type: String,
    default: '',
  },
  isLoading: {
    type: Boolean,
    default: false,
  },
  color: {
    type: String,
    default: 'primary',
  },
});
</script>
