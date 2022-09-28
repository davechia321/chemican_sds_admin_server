<template>
  <v-form v-model="isValidForm">
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      @input="$emit('update:email', $event)"
      :rules="[rules.required]"
      name="login"
      type="text"
      outlined
      dense
    />
    <p class="mb-0">パスワード</p>
    <v-text-field
      @input="$emit('update:password', $event)"
      :rules="[rules.required(password), rules.isRightLengthPassword(password)]"
      name="password"
      id="password"
      type="password"
      outlined
      dense
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { required, isRightLengthPassword } from '@/lib/rule';

export interface LoginFormData {
  email: string;
  password: string;
}

@Component
export default class LoginForm extends Vue {
  @Prop({ type: String, required: true })
  public email!: string;

  @Prop({ type: String, required: true })
  public password!: string;

  public isValidForm: boolean = false;

  public rules = {
    required: required,
    isRightLengthPassword: isRightLengthPassword,
  };

  @Watch('isValidForm')
  onChange() {
    this.$emit('update:isValidForm', this.isValidForm);
  }
}
</script>

<style></style>
