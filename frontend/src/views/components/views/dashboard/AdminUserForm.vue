<template>
  <v-form ref="form" v-model="isValidForm">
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

    <p class="mb-0">部署</p>
    <v-text-field
      :value="department"
      @input="updateDepartment"
      :rules="[required]"
      name="department"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">役職</p>
    <v-text-field
      :value="position"
      @input="updatePosition"
      :rules="[required]"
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
  </v-form>
</template>

<script setup lang="ts">
import { PropType, ref, watch, onMounted } from 'vue';

import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { FormItem } from '@/interfaces/lib/model';
import { RoleId } from '@/lib/enum';
import { roleList } from '@/lib/formItem';
import { required } from '@/lib/rule';

export interface CompanyUserFormData {
  email: string;
  firstName: string;
  lastName: string;
  middleName: string;
}
defineProps({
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

const emits = defineEmits<{
  (e: 'update:firstName', data: string): void;
  (e: 'update:lastName', data: string): void;
  (e: 'update:middleName', data: string): void;
  (e: 'update:email', data: string): void;
  (e: 'update:roleId', data: number): void;
  (e: 'update:companyId', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:department', data: string): void;
  (e: 'update:position', data: string): void;
  (e: 'update:isValidForm', data: boolean): void;
}>();

const isValidForm = ref<boolean>(false);
const form = ref<any | null>(null);
const rules = {
  required: required,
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

const updateEmail = (e: string) => {
  emits('update:email', e);
};

const updateRoleId = (e: number) => {
  emits('update:roleId', e);
};

const updateCompanyId = (e: string) => {
  emits('update:companyId', e);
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

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

watch(
  () => isValidForm.value,
  (count, prevCount) => {
    emits('update:isValidForm', isValidForm.value);
  }
);
</script>
