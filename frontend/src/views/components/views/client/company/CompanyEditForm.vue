<template>
  <v-form
    :value="isValidForm"
    @input="$emit('update:isValidForm', $event)"
    ref="form"
  >
    <v-text-field
      :value="name"
      @input="$emit('update:name', $event)"
      :rules="[rules.required]"
      prepend-icon="domain"
      name="name"
      label="企業名"
      type="text"
    />

    <v-text-field
      :value="parsePhone(phone, 'JP')"
      @input="$emit('update:phone', formatPhoneNumber($event, 'JP'))"
      prepend-icon="call"
      name="phone"
      label="連絡先"
      type="text"
      :rules="[rules.phoneNumber]"
    />

    <v-select
      :items="prices"
      :value="planId"
      @input="$emit('update:planId', $event)"
      label="契約中のプラン(プラン管理ページから変更してください)"
      :disabled="disabled"
    />

    <v-text-field
      v-if="planId >= PlanId.STARTER.value"
      :value="formatSubscribedAt"
      label="契約日"
      prepend-inner-icon="mdi-calendar"
      disabled
    />

    <v-text-field
      v-if="planId >= PlanId.STARTER.value"
      :value="formatRenewedAt"
      label="契約更新日"
      prepend-inner-icon="mdi-calendar"
      disabled
    />
  </v-form>
</template>

<script lang="ts">
import { Component, Vue, Prop, Watch } from 'vue-property-decorator';
import { DateTime } from 'luxon';

import { required } from '@/lib/rule';
import { PlanId } from '@/lib/enum';
import { prices } from '@/lib/formItem';
import { parsePhone, formatPhoneNumber } from '@/lib/formatter';
import { phoneNumber } from '@/lib/rule';

export interface UserProfileEditFormData {
  email: string;
  name: string;
}

@Component
export default class UserProfileEditForm extends Vue {
  @Prop({ type: String, required: true, default: '株式会社Good Moneyger' })
  public name!: string;

  @Prop({ type: String, required: true, default: '+81122223333' })
  public phone!: string;

  @Prop({ type: Number, required: true, default: PlanId.FREE.value })
  public planId!: number;

  @Prop({ type: Boolean, default: true })
  public disabled!: boolean;

  @Prop({ type: Boolean, default: false })
  public isValidForm!: boolean;

  @Prop({ type: String, default: '2022-10-03T06:40:48.580289' })
  public subscribedAt!: string;

  @Prop({ type: String, default: '2023-10-04T06:40:48.580289' })
  public renewedAt!: string;

  public PlanId = PlanId;
  public prices = prices;
  public formatPhoneNumber = formatPhoneNumber;
  public parsePhone = parsePhone;

  public rules = {
    required: required,
    phoneNumber: phoneNumber,
  };

  get formatRenewedAt() {
    return DateTime.fromISO(this.renewedAt).toFormat('yyyy年MM月dd日 HH:mm');
  }

  get formatSubscribedAt() {
    return DateTime.fromISO(this.subscribedAt).toFormat('yyyy年MM月dd日 HH:mm');
  }
}
</script>

<style></style>
