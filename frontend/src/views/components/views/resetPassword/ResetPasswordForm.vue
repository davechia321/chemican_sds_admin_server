<template>
  <v-form v-model="isValidForm" ref="form" @input="updateIsValidForm">
    <p class="mb-0">パスワード</p>
    <v-text-field
      name="password"
      id="password"
      :type="showPassword ? 'text' : 'password'"
      :value="password"
      @input="updatePassword"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPassword = !showPassword"
      :error-messages="errors.first('password')"
      :rules="[required, isRightLengthPassword]"
      hint="8文字以上の大小半角英数字および記号(記号は-_/*+.,!#$%&()~|の中から使えます)"
      outlined
      dense
    />
    <p class="mb-0">パスワード(確認用)</p>
    <v-text-field
      :type="showPasswordConfirmation ? 'text' : 'password'"
      name="passwordComfirmation"
      :append-icon="showPasswordConfirmation ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPasswordConfirmation = !showPasswordConfirmation"
      id="passwordComfirmation"
      :value="passwordComfirmation"
      @input="updatePasswordComfirmation"
      :rules="[
        isComfirmed(password, passwordComfirmation, 'パスワードが一致しません'),
      ]"
      hint="8文字以上の大小半角英数字および記号(記号は-_/*+.,!#$%&()~|の中から使えます)"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { isComfirmed, isRightLengthPassword, required } from '@/lib/rule';

export interface ResetPasswordFormData {
  password: string;
  passwordComfirmation: string;
}

defineProps({
  password: {
    type: String,
    required: true,
  },
  passwordComfirmation: {
    type: String,
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:password', data: string): void;
  (e: 'update:passwordComfirmation', data: string): void;
}>();

const isValidForm = ref<boolean>(false);
const showPassword = ref<boolean>(false);
const showPasswordConfirmation = ref<boolean>(false);

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updatePassword = (e: string) => {
  emits('update:password', e);
};

const updatePasswordComfirmation = (e: string) => {
  emits('update:passwordComfirmation', e);
};
</script>

<style></style>
