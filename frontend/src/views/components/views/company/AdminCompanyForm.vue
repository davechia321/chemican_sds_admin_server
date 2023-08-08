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

    <p class="mb-0">氏名</p>
    <v-row>
      <v-col cols="4">
        <v-text-field
          :value="lastName"
          @input="updateLastName"
          :rules="[required]"
          label="姓"
          name="lastName"
          type="text"
          outlined
          dense
        />
      </v-col>
      <v-col cols="4">
        <v-text-field
          :value="firstName"
          @input="updateFirstName"
          :rules="[required]"
          label="名"
          name="firstName"
          type="text"
          outlined
          dense
        />
      </v-col>
      <v-col cols="4">
        <v-text-field
          :value="middleName"
          @input="updateMiddleName"
          label="ミドルネーム"
          name="middleName"
          type="text"
          outlined
          dense
        />
      </v-col>
    </v-row>

    <p class="mb-0">企業名</p>
    <v-text-field
      :value="companyName"
      @input="updateCompanyName"
      :rules="[rules.required(companyName), isCompanyName]"
      name="companyName"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">部署</p>
    <v-text-field
      :value="department"
      @input="updateDepartment"
      :rules="[required, isDepartmentName]"
      name="department"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">役職</p>
    <v-text-field
      :value="position"
      @input="updatePosition"
      :rules="[required, isPositionName]"
      name="position"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">連絡先</p>
    <v-text-field
      :value="parsePhone(phone, 'JP')"
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
      :rules="[required]"
      name="phone"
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
      :hint="passwordHint"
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
      :hint="passwordHint"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { adminPlans } from '@/lib/formItem';
import {
  isComfirmed,
  isRightLengthPassword,
  required,
  isCompanyName,
  isDepartmentName,
  isPositionName,
} from '@/lib/rule';
import { passwordHint } from '@/lib/constant';

defineProps({
  email: {
    type: String,
    default: true,
  },
  firstName: {
    type: String,
    required: true,
  },
  lastName: {
    type: String,
    required: true,
  },
  middleName: {
    type: String,
    required: true,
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
  phone: {
    type: String,
    required: true,
  },
  department: {
    type: String,
    required: true,
  },
  position: {
    type: String,
    required: true,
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
  (e: 'update:firstName', data: string): void;
  (e: 'update:lastName', data: string): void;
  (e: 'update:middleName', data: string): void;
  (e: 'update:companyName', data: string): void;
  (e: 'update:password', data: string): void;
  (e: 'update:passwordComfirmation', data: string): void;
  (e: 'update:planId', data: number): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:department', data: string): void;
  (e: 'update:position', data: string): void;
  (e: 'update:isValidForm', data: boolean): void;
}>();

const updateEmail = (e: string): void => {
  emits('update:email', e);
};

const updateFirstName = (e: string) => {
  emits('update:firstName', e);
};

const updateLastName = (e: string) => {
  emits('update:lastName', e);
};

const updateMiddleName = (e: string) => {
  emits('update:middleName', e);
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

const updatePhone = (e: string) => {
  emits('update:phone', e);
};

const updateDepartment = (e: string) => {
  emits('update:department', e);
};

const updatePosition = (e: string) => {
  emits('update:position', e);
};
const updateIsValidForm = (e: boolean): void => {
  emits('update:isValidForm', e);
};
</script>

<style></style>
