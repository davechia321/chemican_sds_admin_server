<template>
  <v-form :value="isValidForm" @input="updateIsValidForm" ref="formRef">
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
      :rules="[required, isCompanyName]"
      name="companyName"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">部署名（部署がない場合は「なし」と記載ください）</p>
    <v-text-field
      :value="department"
      @input="updateDepartment"
      :rules="[required, isDepartmentName]"
      name="department"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">役職・職位（役職がない場合は「なし」と記載ください）</p>
    <v-text-field
      :value="position"
      @input="updatePosition"
      :rules="[required, isPositionName]"
      name="position"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">電話番号</p>
    <v-text-field
      :value="parsePhone(phone, 'JP')"
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
      name="phone"
      label="連絡先"
      type="text"
      :rules="[phoneNumber]"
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
      :hint="passwordHint"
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
      :hint="passwordHint"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';

import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { passwordHint } from '@/lib/constant';

import {
  isComfirmed,
  isRightLengthPassword,
  required,
  phoneNumber,
  isCompanyName,
  isDepartmentName,
  isPositionName,
} from '@/lib/rule';

export interface SignUpFormData {
  email: string;
  firstName: string;
  lastName: string;
  middleName: string;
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
    required: true,
  },
  password: {
    type: String,
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:firstName', data: string): void;
  (e: 'update:lastName', data: string): void;
  (e: 'update:middleName', data: string): void;
  (e: 'update:companyName', data: string): void;
  (e: 'update:email', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:department', data: string): void;
  (e: 'update:position', data: string): void;
  (e: 'update:password', data: string): void;
  (e: 'update:passwordComfirmation', data: string): void;
}>();

const showPassword = ref(false);
const showPasswordConfirmation = ref(false);
const passwordComfirmation = ref('');

const formRef = ref(null);

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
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

const updatePhone = (e: string) => {
  emits('update:phone', e);
};

const updateDepartment = (e: string) => {
  emits('update:department', e);
};

const updatePosition = (e: string) => {
  emits('update:position', e);
};

onMounted(() => {
  if (formRef.value) {
    formRef.value.validate();
  }
});
</script>

<style></style>
