<template>
  <v-form
    v-model="isValidForm"
    ref="form"
    lazy-validation
  >
    <v-text-field
      :value="name"
      @input="$emit('update:name', $event)"
      :rules="[rules.required]"
      prepend-icon="person"
      name="name"
      label="ユーザー名"
      type="text"
    />
    <v-text-field
      :value="email"
      @input="$emit('update:email', $event)"
      :rules="[rules.required]"
      prepend-icon="person"
      name="email"
      label="メールアドレス"
      type="text"
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { required } from '@/lib/rule';

export interface UserProfileEditFormData {
    email: string;
    name: string;
}

@Component
export default class UserProfileEditForm extends Vue {
  @Prop({ type: String, required: true })
  public name: string;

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
