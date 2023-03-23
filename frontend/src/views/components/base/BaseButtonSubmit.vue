<template>
  <v-btn
    depressed
    @click="$emit('click')"
    color="primary"
    :loading="isLoading"
    :width="width"
    :disabled="disabled"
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
  disabled: {
    type: Boolean,
    default: false,
  },
  width: {
    type: String,
    default: '100%',
  },
});
</script>
