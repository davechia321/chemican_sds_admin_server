<template>
  <v-form
    v-model="isValidForm"
    ref="form"
    lazy-validation
    @input="updateIsValidForm"
  >
    <v-select
      :items="prices"
      :value="planId"
      @input="updatePlanId"
      :disabled="disabled"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import { prices } from '@/lib/formItem';

export interface PriceFormData {
  planId: number;
}

defineProps({
  planId: {
    type: Number,
    required: true,
  },
  disabled: {
    type: Boolean,
    required: true,
  },
});

const isValidForm = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:planId', data: number): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updatePlanId = (e: number) => {
  emits('update:planId', e);
};
</script>

<style></style>
