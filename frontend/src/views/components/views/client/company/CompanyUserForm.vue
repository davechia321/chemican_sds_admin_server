<template>
  <v-form v-model="isValidForm">
    <v-text-field
      :value="email"
      @input="$emit('update:email', $event)"
      :rules="[rules.required]"
      prepend-icon="person"
      name="email"
      label="メールアドレス"
      type="text"
    />
    <v-text-field
      :value="name"
      @input="$emit('update:name', $event)"
      :rules="[rules.required(name)]"
      prepend-icon="person"
      name="name"
      label="ユーザー名"
      type="text"
    />
    <v-text-field
      :value="password"
      @input="$emit('update:password', $event)"
      :rules="[rules.required(password), rules.isRightLengthPassword(password)]"
      prepend-icon="lock"
      name="password"
      label="パスワード"
      id="password"
      type="password"
    />
    <v-text-field
      :value="passwordComfirmation"
      @input="$emit('update:passwordComfirmation', $event)"
      :rules="[
        rules.isComfirmed(
          password,
          passwordComfirmation,
          'パスワードが一致しません'
        ),
      ]"
      prepend-icon="lock"
      name="passwordComfirmation"
      label="パスワード(確認用)"
      id="passwordComfirmation"
      type="password"
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { required, isComfirmed, isRightLengthPassword } from '@/lib/rule';

export interface CompanyUserFormData {
  email: string;
  name: string;
  password: string;
  passwordComfirmation: string;
}

@Component
export default class CompanyUserForm extends Vue {
  @Prop({ type: String, required: true })
  public name!: string;

  @Prop({ type: String, required: true })
  public email!: string;

  @Prop({ type: String, required: true })
  public password!: string;

  @Prop({ type: String, required: true })
  public passwordComfirmation!: string;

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

<style></style>
