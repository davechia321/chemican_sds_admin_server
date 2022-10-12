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

<script lang="ts">
import { DateTime } from 'luxon';
import { Component, Vue } from 'vue-property-decorator';

import {
  readCompany,
  readUserProfile,
  readPaymentMethods,
} from '@/store/main/getters';
import {
  dispatchCreateSubscriptionSchedule,
  dispatchUpdateSubscriptionSchedule,
} from '@/store/main/actions';

import CompanyPlanConfirmationTable from '@/views/components/views/client/company/CompanyPlanConfirmationTable.vue';
import CompanyUserForm from '@/views/components/views/client/company/CompanyUserForm.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseButtonOutlined from '@/views/components/base/BaseButtonOutlined.vue';
import PlanCard from '@/views/components/views/client/company/PlanCard.vue';
import { PlanId } from '@/lib/enum';

@Component({
  components: {
    CompanyPlanConfirmationTable,
    CompanyUserForm,
    BaseButtonSubmit,
    BaseButtonOutlined,
    PlanCard,
  },
})
export default class Company extends Vue {
  public company = readCompany(this.$store);
  public user = readUserProfile(this.$store);
  public paymentMethods = readPaymentMethods(this.$store);
  public subscribedAt = DateTime.now().toISO();
  public renewedAt = DateTime.now().plus({ year: 1 }).toISO();
  public window = window;
  public planId: number = PlanId.FREE.value;
  public couponCode: string = '';

  get hasSubscription(): boolean {
    return readCompany(this.$store)['plan_id'] >= PlanId.STARTER.value;
  }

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

    this.$router.push({ name: 'dashboard' });
  }

  public async updateSubscriptionSchedule(): Promise<void> {
    await dispatchUpdateSubscriptionSchedule(this.$store, {
      payload: { plan_id: this.planId },
      companyId: readCompany(this.$store)['uuid'],
    });

    this.$router.push({ name: 'dashboard' });
  }

  async mounted() {
    // @ts-ignore
    this.planId = Number(this.$route.query.planId);
  }
}
</script>
