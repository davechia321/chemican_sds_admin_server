<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-column">
      <v-card outlined>
        <v-card-text>
          <CompanyPlanTable
            :showAutoRenewal="company.plan_id >= PlanId.STARTER.value"
            :isAutoRenew="isAutoRenew"
            :subscribedAt="company.subscribed_at"
            :renewedAt="company.renewed_at"
            :maxScanAmount="PlanId.fromPlanId(company.plan_id).maxUploadText"
            :currentScanAmount="currentScanAmount"
            :planId="company.plan_id"
          />
        </v-card-text>
      </v-card>
      <!-- 料金プラン  -->
      <v-container
        fluid
        style="height: 100%"
        class="d-flex flex-column align-center py-10"
        id="top_price"
      >
        <v-flex>
          <v-row class="d-flex justify-center my-5">
            <!-- フリープラン -->
            <v-col cols="10" sm="6" md="3" align="center" class="px-1">
              <PlanCard
                planDescription="まずは試してみたい方へ"
                note="*会員登録直後は一律フリープランとなっており、お客様ご自身で有料プランへ変更されない限りは請求が発生することはありません。"
                :planId="PlanId.FREE.value"
                :isUpgradable="PlanId.FREE.value > company.plan_id"
                :isDowngradable="PlanId.FREE.value < company.plan_id"
                :isCurrentPlan="PlanId.FREE.value == company.plan_id"
                @selectPlan="selectPlan"
              />
            </v-col>

            <!-- スタータープラン -->
            <v-col cols="10" sm="6" md="3" align="center" class="px-1">
              <PlanCard
                planDescription="中小規模の組織やチームのプラン"
                note="* 料金は税別です* SDSは5年に1回、記載内容に変更がないかを確認する義務があります"
                :planId="PlanId.STARTER.value"
                :isUpgradable="PlanId.STARTER.value > company.plan_id"
                :isDowngradable="PlanId.STARTER.value < company.plan_id"
                :isCurrentPlan="PlanId.STARTER.value == company.plan_id"
                @selectPlan="selectPlan"
                isPrimaryColor
              />
            </v-col>

            <!-- ビジネスプラン -->
            <v-col cols="10" sm="6" md="3" align="center" class="px-1">
              <PlanCard
                planDescription="本格的にSDS管理を行うプラン"
                note="* 料金は税別です* SDSは5年に1回、記載内容に変更がないかを確認する義務があります"
                :planId="PlanId.BUSINESS.value"
                :isUpgradable="PlanId.BUSINESS.value > company.plan_id"
                :isDowngradable="PlanId.BUSINESS.value < company.plan_id"
                :isCurrentPlan="PlanId.BUSINESS.value == company.plan_id"
                @selectPlan="selectPlan"
                isPrimaryColor
              />
            </v-col>

            <!-- エンタープライズプラン -->
            <v-col cols="10" sm="6" md="3" align="center" class="px-1">
              <PlanCard
                planDescription="アップロード件数上限なしのプラン"
                note="* 料金は税別です* SDSは5年に1回、記載内容に変更がないかを確認する義務があります"
                :planId="PlanId.ENTERPRISE.value"
                :isUpgradable="PlanId.ENTERPRISE.value > company.plan_id"
                :isDowngradable="PlanId.ENTERPRISE.value < company.plan_id"
                :isCurrentPlan="PlanId.ENTERPRISE.value == company.plan_id"
                @selectPlan="selectPlan"
                isPrimaryColor
              />
            </v-col>
          </v-row>
        </v-flex>
      </v-container>
    </div>
  </div>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { readUserProfile, readCompany } from '@/store/main/getters';
import { PlanId } from '@/lib/enum';

import CompanyPlanTable from '@/views/components/views/client/company/CompanyPlanTable.vue';
import CompanyUserForm from '@/views/components/views/client/company/CompanyUserForm.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import PlanCard from '@/views/components/views/client/company/PlanCard.vue';

@Component({
  components: {
    CompanyPlanTable,
    CompanyUserForm,
    BaseButtonSubmit,
    PlanCard,
  },
})
export default class Company extends Vue {
  public isAutoRenew = false;
  public currentScanAmount = 0;
  public maxScanAmount = 0;
  public PlanId = PlanId;
  public company = readCompany(this.$store);
  public user = readUserProfile(this.$store);

  selectPlan(planId: PlanId) {
    this.$router.push({
      name: 'companySubscription',
      query: {
        // @ts-ignore
        planId: planId,
      },
    });
  }
}
</script>
