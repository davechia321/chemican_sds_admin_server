<template>
  <v-form v-model="isValidForm" @input="updateIsValidForm">
    <p class="mb-0">IPアドレス</p>
    <v-text-field
      :value="ip_address"
      @input="updateIpAddress"
      :rules="[required]"
      name="ip_address"
      label="IPアドレス"
      type="text"
      outlined
      dense
    />

  </v-form>
</template>

<script setup lang="ts">
import { required } from '@/lib/rule';
import { ref } from 'vue';

export interface CompanyWhitelistIpFormData {
  ip_address: string;
}

defineProps({
  ip_address: {
    type: String,
    required: true,
  },
});

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:ip_address', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateIpAddress = (e: string) => {
  emits('update:ip_address', e);
};

</script>

<style></style>