<template>
  <v-form
    v-model="isValidForm"
    ref="form"
    lazy-validation
  >
    <v-select
      :items="prices"
      :value="planId"
      @input="$emit('update:planId', $event)"
      :disabled="!hasPaymentMethod"
    />
    <v-text-field
      :value="couponCode"
      @input="$emit('update:couponCode', $event)"
      prepend-icon="sell"
      name="coupon"
      label="クーポンコード"
      type="text"
      hint="初回登録時のみ有効です"
      :disabled="!hasPaymentMethod"
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';

import { prices } from '@/lib/formItem';

export interface UserProfileEditFormData {
    planId: number;
    couponCode: string;
}

@Component
export default class UserProfileEditForm extends Vue {
  @Prop({ type: Number, required: true })
  public planId: number;

  @Prop({ type: String, required: true })
  public couponCode: string;

  @Prop({ type: Boolean, required: true })
  public hasPaymentMethod: string;

  public isValidForm: boolean = false;
  public prices = prices;
  
  @Watch('isValidForm')
  onChange() {
    this.$emit('update:isValidForm', this.isValidForm);
  }
}
</script>

<style>
</style>
