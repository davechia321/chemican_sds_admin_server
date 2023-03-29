<template>
  <v-container fluid>
    <v-card class="ma-3 pa-3">
      <v-alert :value="!hasPaymentMethod" type="warning">
        クレジットカードを登録してください
      </v-alert>
      <v-card-title primary-title>
        <div class="headline primary--text">料金体系</div>
      </v-card-title>
      <span v-if="hasSubscription && isPaidPlan">
        次回支払日: {{ nextDatePayment }}
      </span>
      <br />
      <span v-if="hasSubscription && isPaidPlan">
        次回更新日: {{ nextDateRenewal }}
      </span>
      <PriceForm
        :planId.sync="planId"
        :disabled="!hasPaymentMethod"
        @update:isValidForm="isValidForm = $event"
      />
      <CouponForm :couponCode.sync="couponCode" :disabled="!hasPaymentMethod" />
      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn
          v-if="!hasSubscription"
          @click="createSubscriptionSchedule"
          :disabled="!hasPaymentMethod"
        >
          申込
        </v-btn>
        <v-btn v-else @click="updateSubscriptionSchedule"> プランを更新 </v-btn>
      </v-card-actions>
    </v-card>
  </v-container>
</template>

<script setup lang="ts">
import { onMounted, ref, computed } from 'vue';
import { store } from '@/store/index';
import { DateTime } from 'luxon';

import { PlanId } from '@/lib/enum';
import {
  dispatchCreateSubscriptionSchedule,
  dispatchGetCompany,
  dispatchGetSubscription,
  dispatchUpdateSubscriptionSchedule,
} from '@/store/main/actionsMain';
import { readCompany, readPaymentMethods } from '@/store/main/getters';
import CouponForm from '@/views/components/views/main/price/CouponForm.vue';
import PriceForm from '@/views/components/views/main/price/PriceForm.vue';

const isValidForm = ref<boolean>(false);
const planId = ref<number>(readCompany(store)['plan_id']);
const couponCode = ref<string>('');

// @ts-ignore
const url: string = process.env.VUE_APP_STRIPE_PAYMENT_DASHBOARD_URL;

const createSubscriptionSchedule = async (): Promise<void> => {
  const form = {
    plan_id: planId.value,
    customer_id: readCompany(store)['customer_id'],
    description: readCompany(store)['name'],
    coupon_code: couponCode.value,
    company_id: readCompany(store)['uuid'],
  };
  await dispatchCreateSubscriptionSchedule(store, {
    payload: form,
    companyId: readCompany(store)['uuid'],
  });
  await dispatchGetCompany(store, {
    companyId: readCompany(store)['uuid'],
  });
};

const updateSubscriptionSchedule = async (): Promise<void> => {
  await dispatchUpdateSubscriptionSchedule(store, {
    payload: { plan_id: planId.value },
    companyId: readCompany(store)['uuid'],
  });
  await dispatchGetCompany(store, {
    companyId: readCompany(store)['uuid'],
  });
};

const getSubscription = async (): Promise<void> => {
  await dispatchGetSubscription(store, readCompany(store)['uuid']);
};

const hasPaymentMethod = computed((): boolean => {
  const methods = readPaymentMethods(store);
  return methods.length > 0;
});

const isPaidPlan = computed((): boolean => {
  return readCompany(store)['plan_id'] >= PlanId.STARTER.value;
});

const hasSubscription = computed((): boolean => {
  return readCompany(store)['plan_id'] >= PlanId.FREE.value;
});

const nextDatePayment = computed((): string => {
  const nextPaidAt = readCompany(store)['next_paid_at'];
  return DateTime.fromISO(nextPaidAt).toFormat('yyyy年MM月dd日');
});

const nextDateRenewal = computed((): string => {
  const renewedAt = readCompany(store)['renewed_at'];
  return DateTime.fromISO(renewedAt).toFormat('yyyy年MM月dd日');
});

onMounted(async () => {
  await getSubscription();
});
</script>
