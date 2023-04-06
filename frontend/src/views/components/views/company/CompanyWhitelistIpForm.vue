<template>
  <v-form v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0 text-right primary--text">あなたのIPアドレス: {{ client_ip }}</p>
    <p class="mb-0">IPアドレス</p>
    <v-text-field
      :value="ip_address"
      @input="updateIpAddress"
      :rules="[required, isIpAddress]"
      name="ip_address"
      label="IPアドレス"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">名前(管理用)</p>
    <v-text-field
      :value="name"
      @input="updateName"
      name="name"
      label="名前"
      type="text"
      outlined
      dense
    />

  </v-form>
</template>

<script setup lang="ts">
import { isIpAddress, required } from '@/lib/rule';
import { ref } from 'vue';

export interface CompanyWhitelistIpFormData {
  ip_address: string;
  name: string;
  client_ip: string;
}

defineProps({
  ip_address: {
    type: String,
    required: true,
  },
  name: {
    type: String
  },
  client_ip: {
    type: String,
  },
});

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:ip_address', data: string): void;
  (e: 'update:name', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateIpAddress = (e: string) => {
  emits('update:ip_address', e);
};

const updateName = (e: string) => {
  emits('update:name', e);
};

</script>

<style></style>