<template>
  <v-form v-model="isValidForm">
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      :value="email"
      @input="$emit('update:email', $event)"
      :rules="[rules.required]"
      name="email"
      label="メールアドレス"
      type="text"
      outlined
      dense
    />

    <p class="mb-0">ユーザー名</p>
    <v-text-field
      :value="name"
      @input="$emit('update:name', $event)"
      :rules="[rules.required(name)]"
      name="name"
      label="ユーザー名"
      type="text"
      outlined
      dense
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { required } from '@/lib/rule';

export interface CompanyUserFormData {
  email: string;
  name: string;
}

@Component
export default class CompanyUserForm extends Vue {
  @Prop({ type: String, required: true })
  public name!: string;

  @Prop({ type: String, required: true })
  public email!: string;

  public isValidForm: boolean = false;

  public rules = {
    required: required,
  };

  @Watch('isValidForm')
  onChange() {
    this.$emit('update:isValidForm', this.isValidForm);
  }
}
</script>

<style></style>
