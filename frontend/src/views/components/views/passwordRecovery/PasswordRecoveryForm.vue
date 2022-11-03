<template>
  <v-form v-model="isValidForm" ref="form" lazy-validation>
    <p class="mb-0">メールアドレス</p>
    <v-text-field
      type="text"
      name="email"
      :value="email"
      @input="$emit('update:email', $event)"
      :rules="[rules.required]"
      outlined
      dense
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
  public email!: string;

  public isValidForm: boolean = false;

  public rules = { required: required };

  @Watch('isValidForm')
  onChange() {
    this.$emit('update:isValidForm', this.isValidForm);
  }
}
</script>

<style></style>
