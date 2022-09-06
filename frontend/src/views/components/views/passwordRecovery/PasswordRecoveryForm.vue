<template>
  <v-form
    v-model="isValidForm"
    ref="form"
    lazy-validation
  >
    <v-text-field
      label="メールアドレス"
      type="text"
      name="email"
      prepend-icon="person"
      :value="email"
      @input="$emit('update:email', $event)"
      :rules="[rules.required]"
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { required } from '@/lib/rule';

export interface ResetPasswordFormData {
  email: string;
}

@Component
export default class ResetPasswordForm extends Vue {
  @Prop({ type: String, required: true })
  public email: string;

  public isValidForm: boolean = false;
  
  public rules = { required: required };
  
  @Watch('isValidForm')
  onChange() {
    this.$emit('update:isValidForm', this.isValidForm);
  }
}
</script>

<style>
</style>
