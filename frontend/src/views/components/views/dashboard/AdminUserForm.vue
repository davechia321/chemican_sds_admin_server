<template>
  <v-form v-model="isValidForm">
    <p class="mb-0">企業</p>
    <v-autocomplete
      :value="companyId"
      @input="updateCompanyId"
      :rules="[rules.required]"
      :items="companyList"
      name="companyId"
      label="企業"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">権限</p>
    <v-select
      :value="roleId"
      @input="updateRoleId"
      :items="roleList"
      name="roleId"
      label="権限"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">メールアドレス</p>
    <v-text-field
      :value="email"
      @input="updateEmail"
      :rules="[rules.required]"
      name="email"
      label="メールアドレス"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">ユーザー名</p>
    <v-text-field
      :value="name"
      @input="updateName"
      :rules="[rules.required(name)]"
      name="name"
      label="ユーザー名"
      type="text"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { watch, ref, PropType } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import { required } from '@/lib/rule';
import { RoleId } from '@/lib/enum';
import { roleList } from '@/lib/formItem';

export interface CompanyUserFormData {
  email: string;
  name: string;
}
defineProps({
  name: {
    type: String,
    required: true,
    value: '',
  },
  email: {
    type: String,
    required: true,
    value: '',
  },
  roleId: {
    type: Number,
    required: true,
    value: RoleId.DEFAULT.value,
  },
  companyId: {
    type: String,
    required: true,
    value: '',
  },
  isValidForm: {
    type: Boolean,
    required: true,
    value: false,
  },
  companyList: {
    type: Array as PropType<Array<FormItem>>,
    required: true,
    value: () => [],
  },
});

const emits = defineEmits<{
  (e: 'update:name', data: string): void;
  (e: 'update:email', data: string): void;
  (e: 'update:roleId', data: number): void;
  (e: 'update:companyId', data: string): void;
  (e: 'update:isValidForm', data: boolean): void;
}>();

const isValidForm = ref<boolean>(false);
const rules = {
  required: required,
};

const updateName = (e: string) => {
  emits('update:name', e);
};

const updateEmail = (e: string) => {
  emits('update:email', e);
};

const updateRoleId = (e: number) => {
  emits('update:roleId', e);
};

const updateCompanyId = (e: string) => {
  emits('update:companyId', e);
};

watch(
  () => isValidForm.value,
  (count, prevCount) => {
    emits('update:isValidForm', isValidForm.value);
  }
);
</script>
