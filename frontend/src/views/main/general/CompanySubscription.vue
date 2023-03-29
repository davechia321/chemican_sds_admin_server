<template>
  <div class="d-flex flex-column py-5 col-12">
    <div class="d-flex flex-column mb-5">
      <v-card outlined class="my-5">
        <v-card-text>
          <div
            class="text-h6 text-left font-weight-bold"
            style="display: inline-block"
          >
            お客様情報
          </div>
          (変更がある場合は<router-link
            :to="{ name: 'company' }"
            style="text-decoration: none"
          >
            <span class="text-body2 mb-3" style="text-decoration: underline"
              >こちら</span
            ></router-link
          >)

          <CompanyTable
            :companyName="company.name"
            :userName="user.name"
            :email="user.email"
            :phone="company.phone"
          />
        </v-card-text>
      </v-card>

      <v-card outlined class="my-5">
        <v-card-text>
          <CompanyPlanOrderTable
            :planId="planId"
            :renewedAt="renewedAt"
            :subscribedAt="subscribedAt"
            :maxScanAmount="10"
          />
        </v-card-text>
      </v-card>
    </div>

    <div class="mb-5">
      <v-flex>
        <v-row class="justify-center">
          <v-col cols="10" sm="4">
            <BaseButtonOutlined
              class="px-2"
              text="戻る"
              @click="$router.push({ name: 'companyPlan' })"
            />
          </v-col>
          <v-col cols="10" sm="4">
            <BaseButtonSubmit
              v-if="payments.length >= 1"
              class="px-2"
              text="決済に進む"
              @click="proceedSubscription"
            />
            <BaseButtonSubmit
              v-else
              class="px-2"
              text="決済クレジットカード情報を入力する"
              @click="proceedPaymentMethod"
            />
          </v-col>
        </v-row>
      </v-flex>
    </div>

    <div>
      <div
        class="text-h6 text-left font-weight-medium"
        style="display: inline-block"
      >
        注意事項
      </div>
      <div class="text-caption text-left">
        当社は決済システム「Stripe」を利用しており、当社ではお客様のクレジットカード情報を保持いたしません。
        ケミカンSDS-OCRのお客様は、ストライプジャパン株式会社の定める以下のプライバシーポリシーに基づき、お客様のクレジットカード情報、氏名、住所等の個人情報や、クッキー（Cookie）を使用して収集可能な、個人を特定できない情報が収集されることに同意したものとみなします。<br />
        グローバルプライバシーポリシー（ストライプジャパン株式会社）
        <a href="https://stripe.com/jp/privacy#5"
          >https://stripe.com/jp/privacy#5</a
        >
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { reactive, ref, onMounted } from 'vue';

import {
  dispatchCreateBillingPortalSession,
  // dispatchGetCompany,
  // dispatchGetPaymentMethods,
} from '@/store/main/actionsMain';
import {
  readCompany,
  readPaymentMethods,
  readUserProfile,
} from '@/store/main/getters';
import { store } from '@/store/index';
import router from '@/router';
import { PlanId } from '@/lib/enum';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import CompanyPlanOrderTable from '@/views/components/views/company/CompanyPlanOrderTable.vue';
import CompanyTable from '@/views/components/views/company/CompanyTable.vue';
// import CompanyUserForm from '@/views/components/views/company/CompanyUserForm.vue';
// import PlanCard from '@/views/components/views/company/PlanCard.vue';

const company = reactive(readCompany(store));
const user = reactive(readUserProfile(store));
const payments = ref<Array<any>>([]);

const subscribedAt = ref<string>(DateTime.now().toISO());
// public renewedAt = DateTime.now().plus({ year: 1 }).toISO();
const renewedAt = ref<string>(
  company.renewed_at ?? DateTime.now().plus({ year: 1 }).toISO()
);
const planId = ref<number>(PlanId.FREE.value);

// const customerPortalUrl = ref<string>('');

const proceedSubscription = (): void => {
  router.push({
    name: 'companySubscriptionConfirm',
    query: {
      // @ts-ignore
      planId: planId.value,
    },
  });
};

const proceedPaymentMethod = async (): Promise<void> => {
  const res = await dispatchCreateBillingPortalSession(store, {
    companyId: readUserProfile(store)['company_id'],
    payload: {
      // @ts-ignore
      url: `${process.env.VUE_APP_DOMAIN}/#/dashboard/company/subscription?planId=${planId.value}`,
    },
  });
  if (res) {
    // @ts-ignore
    window.location.href = res.data.url;
  }
};

// const getCompany = async (): Promise<void> => {
//   await dispatchGetCompany(store, {
//     companyId: readUserProfile(store)['company_id'],
//   });
// };

// const getPaymentMethods = async (): Promise<void> => {
//   await dispatchGetPaymentMethods(store, {
//     customerId: readCompany(store)['customer_id'],
//   });
// };

onMounted(async (): Promise<void> => {
  const query = new URLSearchParams(location.href.split('?')[1]);
  const queryPlanId = query.get('planId');

  planId.value = Number(queryPlanId ?? 0);
  payments.value.push(...readPaymentMethods(store));
});
</script>
