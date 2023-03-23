<template>
  <v-form :value="isValidForm" @input="updateIsValidForm">
    <v-file-input
      @change="updateFile"
      :value="file"
      :rules="[required, fileSize]"
      :show-size="1024"
      counter
      accept=".pdf"
      label="Please put your sds file here to try."
      name="file"
      hint="Only accept .pdf file extension"
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { fileSize, required } from '@/lib/rule';

export interface DemoFormData {
  file: File | null;
}
defineProps({
  file: {
    type: File,
    default: null,
    required: false,
  },
  isValidForm: {
    type: Boolean,
    default: false,
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:file', data: File | null): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateFile = (e: File | null) => {
  emits('update:file', e);
};
</script>

<style></style>
