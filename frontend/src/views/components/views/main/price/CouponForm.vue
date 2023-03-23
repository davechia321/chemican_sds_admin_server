<template>
  <v-form ref="form" v-model="isValidForm" @input="updateIsValidForm">
    <v-text-field
      :value="couponCode"
      @input="updateCouponCode"
      prepend-icon="sell"
      name="coupon"
      label="クーポンコード"
      type="text"
      hint="初回登録時のみ有効です"
      :disabled="disabled"
    />
  </v-form>
</template>

<script setup lang="ts">
import { ref } from 'vue';

export interface PriceFormData {
  couponCode: string;
}

defineProps({
  couponCode: {
    type: String,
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
  (e: 'update:couponCode', data: string): void;
}>();

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateCouponCode = (e: string) => {
  emits('update:couponCode', e);
};
</script>

<style></style>
