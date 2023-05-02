<template>
  <v-form v-model="isValidForm" @input="updateIsValidForm">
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
    <p class="mb-0">氏名</p>
    <v-text-field
      :value="userName"
      @input="updateUserName"
      :rules="[required]"
      name="userName"
      type="text"
      outlined
      dense
    />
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
    <p class="mb-0">電話番号</p>
    <v-text-field
      :value="parsePhone(phone, 'JP')"
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
      name="phone"
      type="text"
      :rules="[phoneNumber]"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { phoneNumber, required } from '@/lib/rule';

export interface SignUpFormData {
  email: string;
  userName: string;
  companyName: string;
  password: string;
  passwordComfirmation: string;
}

defineProps({
  userName: {
    type: String,
    required: true,
  },
  companyName: {
    type: String,
    required: true,
  },
  email: {
    type: String,
    required: true,
  },
  phone: {
    type: String,
    required: true,
    default: '+81122223333',
  },
});

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:userName', data: string): void;
  (e: 'update:companyName', data: string): void;
  (e: 'update:email', data: string): void;
  (e: 'update:phone', data: string): void;
}>();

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

const updatePhone = (e: string) => {
  emits('update:phone', e);
};
</script>

<style></style>
