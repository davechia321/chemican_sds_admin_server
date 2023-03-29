<template>
  <div class="d-flex flex-column py-5 col-12">
    <div class="d-flex flex-column mb-5">
      <v-card outlined class="my-5">
        <v-card-text>
          <CompanyPlanConfirmationTable
            :planId="planId"
            :creditLastDigit="paymentMethods[0].card.last4"
            :creditBrand="paymentMethods[0].card.brand"
            :subscribedAt="subscribedAt"
            :renewedAt="renewedAt"
          />
        </v-card-text>
      </v-card>
    </div>

    <div class="mb-10">
      <div
        class="text-h6 text-left font-weight-medium"
        style="display: inline-block"
      >
        注意事項
      </div>
      <div class="text-caption text-left">
        <ul>
          <li>
            契約に関して、年間契約の期間中の途中解約は原則として承っておりません。
          </li>
          <li>
            料金に関して、利用開始日を起算日として毎月請求させていただきます。
          </li>
          <li>
            年間契約の自動更新を停止されたい場合は、年間契約更新前までに、当社所定の方法にて停止ください。
          </li>
          <li>
            年間契約の途中で、解約等によりサービス利用を終了される場合でも、年間契約が満了するまでの期間分の利用料のお支払い義務が発生いたします。
          </li>
        </ul>
      </div>
    </div>

    <div>
      <v-flex>
        <v-row class="justify-center">
          <v-col cols="10" sm="4">
            <BaseButtonOutlined
              class="px-2"
              text="戻る"
              @click="
                $router.push({
                  name: 'companySubscription',
                  // @ts-ignore
                  query: { planId: planId },
                })
              "
            />
          </v-col>
          <v-col cols="10" sm="4">
            <BaseButtonSubmit
              v-if="hasSubscription"
              class="px-2"
              text="注意事項に同意して申し込む"
              @click="updateSubscriptionSchedule"
            />
            <BaseButtonSubmit
              v-else
              class="px-2"
              text="注意事項に同意して申し込む"
              @click="createSubscriptionSchedule"
            />
          </v-col>
        </v-row>
      </v-flex>
    </div>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { computed, ref, onMounted } from 'vue';

import {
  dispatchCreateSubscriptionSchedule,
  dispatchUpdateSubscriptionSchedule,
} from '@/store/main/actionsMain';
import { readCompany, readPaymentMethods } from '@/store/main/getters';
import { store } from '@/store/index';
import router from '@/router';
import { PlanId } from '@/lib/enum';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import CompanyPlanConfirmationTable from '@/views/components/views/company/CompanyPlanConfirmationTable.vue';

// const company = ref(readCompany(store));
// const user = ref(readUserProfile(store));
const paymentMethods = ref(readPaymentMethods(store));
const subscribedAt = ref<string>(DateTime.now().toISO());
const renewedAt = ref<string>(DateTime.now().plus({ year: 1 }).toISO());
const planId = ref<number>(PlanId.FREE.value);
const couponCode = ref<string>('');

const hasSubscription = computed((): boolean => {
  return readCompany(store)['plan_id'] >= PlanId.STARTER.value;
});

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

  router.push({ name: 'dashboard' });
};

const updateSubscriptionSchedule = async (): Promise<void> => {
  await dispatchUpdateSubscriptionSchedule(store, {
    payload: { plan_id: planId.value },
    companyId: readCompany(store)['uuid'],
  });

  router.push({ name: 'dashboard' });
};

onMounted((): void => {
  const query = new URLSearchParams(location.href.split('?')[1]);
  const queryPlanId = query.get('planId');
  planId.value = Number(queryPlanId ?? 0);
});
</script>
