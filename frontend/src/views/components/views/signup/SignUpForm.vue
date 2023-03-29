<template>
  <v-form :value="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      :value="email"
      @input="updateEmail"
      :rules="[required]"
      name="email"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">ユーザー名</p>
    <v-text-field
      :value="userName"
      @input="updateUserName"
      :rules="[required]"
      name="userName"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">企業名</p>
    <v-text-field
      :value="companyName"
      @input="updateCompanyName"
      :rules="[required]"
      name="companyName"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">パスワード</p>
    <v-text-field
      :value="password"
      @input="updatePassword"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPassword = !showPassword"
      :type="showPassword ? 'text' : 'password'"
      :rules="[required, isRightLengthPassword]"
      name="password"
      id="password"
      outlined
      dense
    />

    <p class="mb-0">パスワード(確認用)</p>
    <v-text-field
      v-model="passwordComfirmation"
      :append-icon="showPasswordConfirmation ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPasswordConfirmation = !showPasswordConfirmation"
      :type="showPasswordConfirmation ? 'text' : 'password'"
      :rules="[
        isComfirmed(password, passwordComfirmation, 'パスワードが一致しません'),
      ]"
      name="passwordComfirmation"
      id="passwordComfirmation"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { isComfirmed, isRightLengthPassword, required } from '@/lib/rule';

export interface SignUpFormData {
  email: string;
  userName: string;
  companyName: string;
  password: string;
  passwordComfirmation: string;
}

defineProps({
  isValidForm: {
    type: Boolean,
    required: true,
  },
  email: {
    type: String,
    required: true,
  },
  userName: {
    type: String,
    required: true,
  },
  companyName: {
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
  (e: 'update:userName', data: string): void;
  (e: 'update:companyName', data: string): void;
  (e: 'update:email', data: string): void;
  (e: 'update:password', data: string): void;
  (e: 'update:passwordComfirmation', data: string): void;
}>();

const showPassword = ref(false);
const showPasswordConfirmation = ref(false);
const passwordComfirmation = ref('');

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateUserName = (e: string) => {
  emits('update:userName', e);
};

const updateCompanyName = (e: string) => {
  emits('update:companyName', e);
};

const updateEmail = (e: string) => {
  emits('update:email', e);
};

const updatePassword = (e: string) => {
  emits('update:password', e);
};

const updatePasswordComfirmation = (e: string) => {
  emits('update:passwordComfirmation', e);
};
</script>

<style></style>
