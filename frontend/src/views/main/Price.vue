<template>
  <v-container fluid>
    <v-card class="ma-3 pa-3">
      <v-alert
        :value="!hasPaymentMethod"
        type="warning"
      >
        クレジットカードを登録してください
      </v-alert>
      <v-card-title primary-title>
        <div class="headline primary--text">料金体系</div>
      </v-card-title>
      <v-form
        ref="form"
        lazy-validation
      >
        <v-select
          :items="prices"
          v-model="planId"
          :disabled="!hasPaymentMethod"
        />
      <v-text-field
        v-model="couponCode"
        prepend-icon="sell"
        name="coupon"
        label="クーポンコード"
        type="text"
        hint="初回登録時のみ有効です"
        :disabled="!hasPaymentMethod"
      />
      </v-form>
      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn @click="createSubscriptionSchedule" :disabled="!hasPaymentMethod">
          申込
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-container>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { prices } from '@/lib/formItem';
import { readPaymentMethods, readCompany } from '@/store/main/getters';
import { dispatchCreateSubscriptionSchedule } from '@/store/main/actions';

@Component
export default class Dashboard extends Vue {
  public prices = prices;
  public planId = readCompany(this.$store)['plan_id'];
  public couponCode = '';

  // @ts-ignore
  public url: string = process.env.VUE_APP_STRIPE_PAYMENT_DASHBOARD_URL;

  public async createSubscriptionSchedule(): Promise<void> {
    const form = {
      plan_id: this.planId,
      customer_id: readCompany(this.$store)['customer_id'],
      description: readCompany(this.$store)['name'],
      coupon_code: this.couponCode,
    }
    await dispatchCreateSubscriptionSchedule(this.$store, {
      payload: form,
      companyId: readCompany(this.$store)['uuid'],
    });
  }

  get hasPaymentMethod(): boolean {
    const methods = readPaymentMethods(this.$store)
    return methods.length > 0;
  }
}
</script>
