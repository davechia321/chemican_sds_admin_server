<template>
  <v-form v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      @input="updateEmail"
      :rules="[required]"
      name="login"
      type="text"
      outlined
      dense
    />
    <p class="mb-0">パスワード</p>
    <v-text-field
      @input="updatePassword"
      :rules="[required, isRightLengthPasswordForLogin]"
      name="password"
      id="password"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPassword = !showPassword"
      :type="showPassword ? 'text' : 'password'"
      :hint="passwordHintForLogin"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { isRightLengthPasswordForLogin, required } from '@/lib/rule';
import { passwordHintForLogin } from '@/lib/constant';

export interface LoginFormData {
  email: string;
  password: string;
}

const props = defineProps({
  email: {
    type: String,
    required: true,
  },
  password: {
    type: String,
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:email', data: string): void;
  (e: 'update:password', data: string): void;
}>();

const isValidForm = ref<boolean>(false);
const showPassword = ref(false);

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateEmail = (e: string) => {
  emits('update:email', e);
};

const updatePassword = (e: string) => {
  emits('update:password', e);
};
</script>

<style></style>
