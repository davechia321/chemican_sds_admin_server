<template>
  <v-form :value="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      :value="email"
      @input="updateEmail"
      :rules="[rules.required]"
      name="email"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">ユーザー名</p>
    <v-text-field
      :value="userName"
      @input="updateUserName"
      :rules="[rules.required(userName)]"
      name="userName"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">企業名</p>
    <v-text-field
      :value="companyName"
      @input="updateCompanyName"
      :rules="[rules.required(companyName)]"
      name="companyName"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">プラン</p>
    <v-select
      :items="adminPlans"
      :value="planId"
      @input="updatePlanId"
      label="プラン"
    />

    <p class="mb-0">パスワード</p>
    <v-text-field
      :value="password"
      @input="updatePassword"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPassword = !showPassword"
      :type="showPassword ? 'text' : 'password'"
      :rules="[rules.required(password), rules.isRightLengthPassword(password)]"
      name="password"
      id="password"
      outlined
      dense
    />

    <p class="mb-0">パスワード(確認用)</p>
    <v-text-field
      :value="passwordComfirmation"
      @input="updatePasswordComfirmation"
      :append-icon="showPasswordConfirmation ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPasswordConfirmation = !showPasswordConfirmation"
      :type="showPasswordConfirmation ? 'text' : 'password'"
      :rules="[
        rules.isComfirmed(
          password,
          passwordComfirmation,
          'パスワードが一致しません'
        ),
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

import { required, isComfirmed, isRightLengthPassword } from '@/lib/rule';
import { adminPlans } from '@/lib/formItem';

export interface CompanyForm {
  email: string;
  userName: string;
  companyName: string;
  password: string;
  passwordComfirmation: string;
  planId: number;
}

defineProps({
  email: {
    type: String,
    default: true,
  },
  userName: {
    type: String,
    default: true,
  },
  companyName: {
    type: String,
    default: true,
  },
  planId: {
    type: Number,
    default: true,
  },
  password: {
    type: String,
    default: true,
  },
  passwordComfirmation: {
    type: String,
    default: true,
  },
  isValidForm: {
    type: Boolean,
    default: true,
  },
});

const showPassword = ref<boolean>(false);
const showPasswordConfirmation = ref<boolean>(false);

const rules = {
  required: required,
  isComfirmed: isComfirmed,
  isRightLengthPassword: isRightLengthPassword,
};

const emits = defineEmits<{
  (e: 'update:email', data: string): void;
  (e: 'update:userName', data: string): void;
  (e: 'update:companyName', data: string): void;
  (e: 'update:password', data: string): void;
  (e: 'update:passwordComfirmation', data: string): void;
  (e: 'update:planId', data: number): void;
  (e: 'update:isValidForm', data: boolean): void;
}>();

const updateEmail = (e: string): void => {
  emits('update:email', e);
};

const updateUserName = (e: string): void => {
  emits('update:userName', e);
};

const updateCompanyName = (e: string): void => {
  emits('update:companyName', e);
};

const updatePassword = (e: string): void => {
  emits('update:password', e);
};

const updatePasswordComfirmation = (e: string): void => {
  emits('update:passwordComfirmation', e);
};

const updatePlanId = (e: number): void => {
  emits('update:planId', e);
};

const updateIsValidForm = (e: boolean): void => {
  emits('update:isValidForm', e);
};
</script>

<style></style>
