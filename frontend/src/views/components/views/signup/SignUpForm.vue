<template>
  <v-form
    @keyup.enter="submit"
    v-model="isValidForm"
  >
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
        :value="userName"
        @input="$emit('update:userName', $event)"
        :rules="[rules.required(userName)]"
        prepend-icon="person"
        name="userName"
        label="ユーザー名"
        type="text"
    />
    <v-text-field
        :value="companyName"
        @input="$emit('update:companyName', $event)"
        :rules="[rules.required(companyName)]"
        prepend-icon="person"
        name="companyName"
        label="企業名"
        type="text"
    />
    <v-text-field
        :value="password"
        @input="$emit('update:password', $event)"
        :rules="[
          rules.required(password),
          rules.isRightLengthPassword(password),
        ]"
        prepend-icon="lock"
        name="password"
        label="パスワード"
        id="password"
        type="password"
    />
    <v-text-field
        v-model="passwordComfirmation"
        :rules="[
        rules.isComfirmed(
            password,
            passwordComfirmation,
            'パスワードが一致しません'
          )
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
  public userName: string = '';
  
  @Prop({ type: String, required: true })
  public companyName: string = '';
  
  @Prop({ type: String, required: true })
  public email: string = '';
  
  @Prop({ type: String, required: true })
  public password: string = '';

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
