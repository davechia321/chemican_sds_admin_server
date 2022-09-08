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
      :disabled="disabled"
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';

import { prices } from '@/lib/formItem';

export interface PriceFormData {
    planId: number;
}

@Component
export default class PriceForm extends Vue {
  @Prop({ type: Number, required: true })
  public planId: number;

  @Prop({ type: Boolean, required: true })
  public disabled: boolean;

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
