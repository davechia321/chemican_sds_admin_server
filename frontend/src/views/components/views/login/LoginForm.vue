<template>
  <v-form @keyup.enter="submit" v-model="isValidForm">
    <v-text-field
      @keyup.enter="submit"
      @input="$emit('update:email', $event)"
      :rules="[rules.required]"
      prepend-icon="person"
      name="login"
      label="Login"
      type="text"
    />
    <v-text-field
      @keyup.enter="submit"
      @input="$emit('update:password', $event)"
      :rules="[rules.required(password)]"
      prepend-icon="lock"
      name="password"
      label="Password"
      id="password"
      type="password"
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { required } from '@/lib/rule';

export interface LoginFormData {
    email: string;
    password: string;
}

@Component
export default class SignUpForm extends Vue {
  @Prop({ type: String, required: true })
  public email: string = '';
  
  @Prop({ type: String, required: true })
  public password: string = '';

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
