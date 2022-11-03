<template>
  <v-form v-model="isValidForm">
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      :value="email"
      @input="$emit('update:email', $event)"
      :rules="[rules.required]"
      name="email"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">ユーザー名</p>
    <v-text-field
      :value="userName"
      @input="$emit('update:userName', $event)"
      :rules="[rules.required(userName)]"
      name="userName"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">企業名</p>
    <v-text-field
      :value="companyName"
      @input="$emit('update:companyName', $event)"
      :rules="[rules.required(companyName)]"
      name="companyName"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">パスワード</p>
    <v-text-field
      :value="password"
      @input="$emit('update:password', $event)"
      :append-icon="showPassword ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPassword = !showPassword"
      :type="showPassword ? 'text' : 'password'"
      :rules="[rules.required(password), rules.isRightLengthPassword(password)]"
      name="password"
      id="password"
      outlined
      dense
    />

    <p class="mb-0">パスワード(確認用)</p>
    <v-text-field
      v-model="passwordComfirmation"
      :append-icon="showPasswordConfirmation ? 'mdi-eye' : 'mdi-eye-off'"
      @click:append="showPasswordConfirmation = !showPasswordConfirmation"
      :type="showPasswordConfirmation ? 'text' : 'password'"
      :rules="[
        rules.isComfirmed(
          password,
          passwordComfirmation,
          'パスワードが一致しません'
        ),
      ]"
      name="passwordComfirmation"
      id="passwordComfirmation"
      outlined
      dense
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { required, isComfirmed, isRightLengthPassword } from '@/lib/rule';

export interface SignUpFormData {
  email: string;
  userName: string;
  companyName: string;
  password: string;
  passwordComfirmation: string;
}

@Component
export default class SignUpForm extends Vue {
  @Prop({ type: String, required: true })
  public userName!: string;

  @Prop({ type: String, required: true })
  public companyName!: string;

  @Prop({ type: String, required: true })
  public email!: string;

  @Prop({ type: String, required: true })
  public password!: string;

  public passwordComfirmation: string = '';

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
