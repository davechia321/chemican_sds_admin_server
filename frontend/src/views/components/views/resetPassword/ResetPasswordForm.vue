<template>
  <v-form v-model="isValidForm" ref="form">
    <p class="mb-0">パスワード</p>
    <v-text-field
      name="password"
      id="password"
      :type="showPassword ? 'text' : 'password'"
      :value="password"
      @input="$emit('update:password', $event)"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPassword = !showPassword"
      :error-messages="errors.first('password')"
      :rules="[rules.required(password), rules.isRightLengthPassword(password)]"
      outlined
      dense
    />
    <p class="mb-0">パスワード(確認用)</p>
    <v-text-field
      :type="showPasswordConfirmation ? 'text' : 'password'"
      name="passwordComfirmation"
      :append-icon="showPasswordConfirmation ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPasswordConfirmation = !showPasswordConfirmation"
      id="passwordComfirmation"
      :value="passwordComfirmation"
      @input="$emit('update:passwordComfirmation', $event)"
      :rules="[
        rules.isComfirmed(
          password,
          passwordComfirmation,
          'パスワードが一致しません'
        ),
      ]"
      outlined
      dense
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Prop, Vue, Watch } from 'vue-property-decorator';

import { isComfirmed, isRightLengthPassword, required } from '@/lib/rule';

export interface ResetPasswordFormData {
  password: string;
  passwordComfirmation: string;
}

@Component
export default class ResetPasswordForm extends Vue {
  @Prop({ type: String, required: true })
  public password!: string;

  @Prop({ type: String, required: true })
  public passwordComfirmation!: string;

  public isValidForm: boolean = false;
  public showPassword: boolean = false;
  public showPasswordConfirmation: boolean = false;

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

<style></style>
