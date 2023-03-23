<template>
  <v-form
    v-model="isValidForm"
    ref="form"
    lazy-validation
    @input="updateIsValidForm"
  >
    <v-text-field
      :value="name"
      @input="updateName"
      :rules="[required]"
      prepend-icon="person"
      name="name"
      label="ユーザー名"
      type="text"
    />
    <v-text-field
      :value="email"
      @input="updateEmail"
      :rules="[required]"
      prepend-icon="mdi-email-outline"
      name="email"
      label="メールアドレス"
      type="text"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { required } from '@/lib/rule';

export interface UserProfileEditFormData {
  email: string;
  name: string;
}

defineProps({
  name: {
    type: String,
    required: true,
  },
  email: {
    type: String,
    required: true,
  },
});

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:email', data: string): void;
  (e: 'update:name', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateEmail = (e: string) => {
  emits('update:email', e);
};

const updateName = (e: string) => {
  emits('update:name', e);
};
</script>

<style></style>
