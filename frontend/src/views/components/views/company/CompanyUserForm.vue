<template>
  <v-form ref="form" v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      :value="email"
      @input="updateEmail"
      :rules="[required]"
      name="email"
      label="メールアドレス"
      type="text"
      outlined
      dense
    />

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

    <p class="mb-0">部署名</p>
    <v-text-field
      :value="department"
      @input="updateDepartment"
      :rules="[required, isDepartmentName]"
      name="department"
      label="部署名"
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
      label="役職"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">電話番号</p>
    <v-text-field
      :value="parsePhone(phone, 'JP')"
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
      name="phone"
      label="電話番号"
      type="text"
      :rules="[phoneNumber]"
      outlined
      dense
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import {
  required,
  phoneNumber,
  isCompanyName,
  isDepartmentName,
  isPositionName,
} from '@/lib/rule';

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

const isValidForm = ref<boolean>(false);
const form = ref<any | null>(null);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:email', data: string): void;
  (e: 'update:firstName', data: string): void;
  (e: 'update:lastName', data: string): void;
  (e: 'update:middleName', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:department', data: string): void;
  (e: 'update:position', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};
const updateEmail = (e: string) => {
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
</script>

<style></style>
