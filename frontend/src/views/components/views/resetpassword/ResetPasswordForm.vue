<template>
  <v-form
    @keyup.enter="submit"
    v-model="isValidForm"
    ref="form"
    @submit.prevent=""
    lazy-validation
  >
    <v-text-field
      prepend-icon="lock"
      name="password"
      label="パスワード"
      id="password"
      type="password"
      :value="password"
      @input="$emit('update:password', $event)"
      :error-messages="errors.first('password')"
      :rules="[
        rules.required(password),
        rules.isRightLengthPassword(password),
      ]"
    />
    <v-text-field
      type="password"
      prepend-icon="lock"
      name="passwordComfirmation"
      label="パスワード(確認用)"
      id="passwordComfirmation"
      :value="passwordComfirmation"
      @input="$emit('update:passwordComfirmation', $event)"
      :rules="[
        rules.isComfirmed(
          password,
          passwordComfirmation,
          'パスワードが一致しません'
        )
      ]"
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { required, isComfirmed, isRightLengthPassword } from '@/lib/rule';

export interface ResetPasswordFormData {
  password: string;
  passwordComfirmation: string;
}

@Component
export default class ResetPasswordForm extends Vue {
  @Prop({ type: String, required: true })
  public password: string = '';

  @Prop({ type: String, required: true })
  public passwordComfirmation: string = '';

  public isValidForm: boolean = false;
  
  public rules = {
    required: required,
    isComfirmed: isComfirmed,
    isRightLengthPassword: isRightLengthPassword,
  };
  
  @Watch('isValidForm')
  onChange() {
    this.$emit('update:isValidForm', this.isValidForm);
  }
}
</script>

<style>
</style>
