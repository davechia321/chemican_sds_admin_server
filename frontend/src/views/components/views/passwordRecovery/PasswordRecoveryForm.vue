<template>
  <v-form
    v-model="isValidForm"
    ref="form"
    lazy-validation
    @input="updateIsValidForm"
  >
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      type="text"
      name="email"
      :value="email"
      @input="updateEmail"
      :rules="[required]"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { required } from '@/lib/rule';

export interface ResetPasswordFormData {
  email: string;
}

defineProps({
  email: {
    type: String,
    required: true,
  },
});

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:email', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateEmail = (e: string) => {
  emits('update:email', e);
};
</script>

<style></style>
