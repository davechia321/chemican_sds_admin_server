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

<script lang="ts">
import { DateTime } from 'luxon';
import { Component, Vue } from 'vue-property-decorator';

import { PlanId } from '@/lib/enum';
import {
  dispatchCreateSubscriptionSchedule,
  dispatchGetCompany,
  dispatchGetSubscription,
  dispatchUpdateSubscriptionSchedule,
} from '@/store/main/actions';
import { readCompany, readPaymentMethods } from '@/store/main/getters';
import CouponForm from '@/views/components/views/main/price/CouponForm.vue';
import PriceForm from '@/views/components/views/main/price/PriceForm.vue';

@Component({
  components: {
    PriceForm,
    CouponForm,
  },
})
export default class Dashboard extends Vue {
  public isValidForm: boolean = false;
  public planId = readCompany(this.$store)['plan_id'];
  public couponCode = '';
  public nextPaidAt: Date = new Date();

  // @ts-ignore
  public url: string = process.env.VUE_APP_STRIPE_PAYMENT_DASHBOARD_URL;

  public async createSubscriptionSchedule(): Promise<void> {
    const form = {
      plan_id: this.planId,
      customer_id: readCompany(this.$store)['customer_id'],
      description: readCompany(this.$store)['name'],
      coupon_code: this.couponCode,
      company_id: readCompany(this.$store)['uuid'],
    };
    await dispatchCreateSubscriptionSchedule(this.$store, {
      payload: form,
      companyId: readCompany(this.$store)['uuid'],
    });
    await dispatchGetCompany(this.$store, {
      companyId: readCompany(this.$store)['uuid'],
    });
  }

  public async updateSubscriptionSchedule(): Promise<void> {
    await dispatchUpdateSubscriptionSchedule(this.$store, {
      payload: { plan_id: this.planId },
      companyId: readCompany(this.$store)['uuid'],
    });
    await dispatchGetCompany(this.$store, {
      companyId: readCompany(this.$store)['uuid'],
    });
  }

  public async getSubscription(): Promise<void> {
    await dispatchGetSubscription(
      this.$store,
      readCompany(this.$store)['uuid']
    );
  }

  get hasPaymentMethod(): boolean {
    const methods = readPaymentMethods(this.$store);
    return methods.length > 0;
  }

  get isPaidPlan(): boolean {
    return readCompany(this.$store)['plan_id'] >= PlanId.STARTER.value;
  }

  get hasSubscription(): boolean {
    return readCompany(this.$store)['plan_id'] >= PlanId.FREE.value;
  }

  get nextDatePayment(): string {
    const nextPaidAt = readCompany(this.$store)['next_paid_at'];
    return DateTime.fromISO(nextPaidAt).toFormat('yyyy年MM月dd日');
  }

  get nextDateRenewal(): string {
    const renewedAt = readCompany(this.$store)['renewed_at'];
    return DateTime.fromISO(renewedAt).toFormat('yyyy年MM月dd日');
  }

  async mounted() {
    await this.getSubscription();
  }
}
</script>
