<template>
  <v-form :value="isValidForm" @input="updateIsValidForm" ref="form">
    <v-text-field
      :value="name"
      @input="updateName"
      :rules="[required]"
      prepend-icon="domain"
      name="name"
      label="企業名"
      type="text"
    />

    <v-text-field
      :value="parsePhone(phone, 'JP')"
      @input="updatePhone(formatPhoneNumber($event, 'JP'))"
      prepend-icon="call"
      name="phone"
      label="連絡先"
      type="text"
      :rules="[phoneNumber]"
    />

    <v-select
      :items="prices"
      :value="planId"
      @input="updatePlanId"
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

<script setup lang="ts">
import { computed } from 'vue';
import { DateTime } from 'luxon';

import { PlanId } from '@/lib/enum';
import { formatPhoneNumber, parsePhone } from '@/lib/formatter';
import { prices } from '@/lib/formItem';
import { phoneNumber, required } from '@/lib/rule';

export interface UserProfileEditFormData {
  email: string;
  name: string;
}
const props = defineProps({
  name: {
    type: String,
    default: '株式会社Good Moneyger',
    required: true,
  },
  phone: {
    type: String,
    default: '+81122223333',
    required: true,
  },
  planId: {
    type: Number,
    default: PlanId.FREE.value,
    required: true,
  },
  disabled: {
    type: Boolean,
    default: true,
    required: false,
  },
  isValidForm: {
    type: Boolean,
    default: false,
    required: false,
  },
  subscribedAt: {
    type: String,
    default: '2022-10-03T06:40:48.580289',
  },
  renewedAt: {
    type: String,
    default: '2023-10-04T06:40:48.580289',
  },
});

const emits = defineEmits<{
  (e: 'update:isValidForm', data: boolean): void;
  (e: 'update:name', data: string): void;
  (e: 'update:phone', data: string): void;
  (e: 'update:planId', data: number): void;
}>();

const formatRenewedAt = computed((): string => {
  return DateTime.fromISO(props.renewedAt).toFormat('yyyy年MM月dd日 HH:mm');
});

const formatSubscribedAt = computed((): string => {
  return DateTime.fromISO(props.subscribedAt).toFormat('yyyy年MM月dd日 HH:mm');
});

const updateIsValidForm = (e: boolean) => {
  emits('update:isValidForm', e);
};

const updateName = (e: string) => {
  emits('update:name', e);
};

const updatePhone = (e: string) => {
  emits('update:phone', e);
};

const updatePlanId = (e: number) => {
  emits('update:planId', e);
};
</script>

<style></style>
