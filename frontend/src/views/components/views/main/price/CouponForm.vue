<template>
  <v-form
    ref="form"
    v-model="isValidForm"
  >
    <v-text-field
      :value="couponCode"
      @input="$emit('update:couponCode', $event)"
      prepend-icon="sell"
      name="coupon"
      label="クーポンコード"
      type="text"
      hint="初回登録時のみ有効です"
      :disabled="disabled"
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';

export interface PriceFormData {
    couponCode: string;
}

@Component
export default class PriceForm extends Vue {
  @Prop({ type: String, required: true })
  public couponCode: string;

  @Prop({ type: Boolean, required: true })
  public disabled: boolean;


  public isValidForm: boolean = false;
  
  @Watch('isValidForm')
  onChange() {
    this.$emit('update:isValidForm', this.isValidForm);
  }
}
</script>

<style>
</style>
