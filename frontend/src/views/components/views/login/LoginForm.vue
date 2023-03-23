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
      :rules="[required, isRightLengthPassword]"
      name="password"
      id="password"
      type="password"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { isRightLengthPassword, required } from '@/lib/rule';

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
