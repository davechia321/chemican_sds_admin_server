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

<script lang="ts">
import { DateTime } from 'luxon';
import { Component, Vue } from 'vue-property-decorator';

import {
  readCompany,
  readUserProfile,
  readPaymentMethods,
} from '@/store/main/getters';
import {
  dispatchGetPaymentMethods,
  dispatchGetCompany,
  dispatchCreateBillingPortalSession,
} from '@/store/main/actions';

import CompanyTable from '@/views/components/views/client/company/CompanyTable.vue';
import CompanyPlanOrderTable from '@/views/components/views/client/company/CompanyPlanOrderTable.vue';
import CompanyUserForm from '@/views/components/views/client/company/CompanyUserForm.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import PlanCard from '@/views/components/views/client/company/PlanCard.vue';
import { PlanId } from '@/lib/enum';

@Component({
  components: {
    CompanyTable,
    CompanyPlanOrderTable,
    CompanyUserForm,
    BaseButtonSubmit,
    BaseButtonOutlined,
    PlanCard,
  },
})
export default class CompanySubscription extends Vue {
  public company = readCompany(this.$store);
  public user = readUserProfile(this.$store);
  public payments = [];
  public window = window;

  public subscribedAt = DateTime.now().toISO();
  // public renewedAt = DateTime.now().plus({ year: 1 }).toISO();
  public renewedAt =
    this.company.renewed_at ?? DateTime.now().plus({ year: 1 }).toISO();
  public planId = PlanId.FREE.value;

  public customerPortalUrl = '';

  proceedSubscription() {
    this.$router.push({
      name: 'companySubscriptionConfirm',
      query: {
        // @ts-ignore
        planId: this.planId,
      },
    });
  }

  async proceedPaymentMethod() {
    const res = await dispatchCreateBillingPortalSession(this.$store, {
      companyId: readUserProfile(this.$store)['company_id'],
      payload: {
        // @ts-ignore
        url: `${process.env.VUE_APP_DOMAIN}/#/dashboard/company/subscription?planId=${this.planId}`,
      },
    });
    if (res) {
      // @ts-ignore
      this.window.location.href = res.data.url;
    }
  }

  async getCompany(): Promise<void> {
    await dispatchGetCompany(this.$store, {
      companyId: readUserProfile(this.$store)['company_id'],
    });
  }

  async getPaymentMethods(): Promise<void> {
    await dispatchGetPaymentMethods(this.$store, {
      customerId: readCompany(this.$store)['customer_id'],
    });
  }

  async mounted() {
    // @ts-ignore
    this.planId = Number(this.$route.query.planId);
    // @ts-ignore
    this.payments.push(...readPaymentMethods(this.$store));
  }
}
</script>
