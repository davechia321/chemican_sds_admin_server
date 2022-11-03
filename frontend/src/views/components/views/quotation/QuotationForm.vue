<template>
  <v-form v-model="isValidForm">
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
    <p class="mb-0">氏名</p>
    <v-text-field
      :value="userName"
      @input="$emit('update:userName', $event)"
      :rules="[rules.required(userName)]"
      name="userName"
      type="text"
      outlined
      dense
    />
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
    <p class="mb-0">連絡先</p>
    <v-text-field
      :value="parsePhone(phone, 'JP')"
      @input="$emit('update:phone', formatPhoneNumber($event, 'JP'))"
      name="phone"
      type="text"
      outlined
      dense
      :rules="[rules.phoneNumber]"
    />

    <p class="mb-0">プラン</p>
    <v-select
      :value="planId"
      @input="$emit('update:planId', $event)"
      :items="quotations"
      name="plan"
      outlined
      dense
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';

import { required, phoneNumber } from '@/lib/rule';
import { parsePhone, formatPhoneNumber } from '@/lib/formatter';
import { quotations } from '@/lib/formItem';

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

  @Prop({ type: String, required: true, default: '+81122223333' })
  public phone!: string;

  @Prop({ type: Number, required: true })
  public planId!: number;

  public isValidForm: boolean = false;

  public rules = {
    required: required,
    phoneNumber: phoneNumber,
  };

  @Watch('isValidForm')
  onChange() {
    this.$emit('update:isValidForm', this.isValidForm);
  }

  public formatPhoneNumber = formatPhoneNumber;
  public parsePhone = parsePhone;
  public quotations = quotations;
}
</script>

<style></style>
