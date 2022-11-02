<template>
  <v-content>
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">
            ケミカン SDS-OCR見積書ダウンロード
          </div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5" align-self="center">
              <v-img src="/img/quotation.png" aspect-ratio="1.4" contain />
              <div class="text-body-1 text-center mt-3">
                ケミカン SDS-OCRのお見積書をダウンロードすることができます。
              </div>
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center">
                入力されたメールアドレスに、<br />
                見積書をお送りいたします。
              </div>
              <BaseFormCard header="利用検討ガイドダウンロード">
                <template v-slot:content>
                  <v-card-text>
                    <QuotationForm
                      :email.sync="email"
                      :userName.sync="userName"
                      :companyName.sync="companyName"
                      :phone.sync="phone"
                      :planId.sync="planId"
                      @update:isValidForm="isValidForm = $event"
                    />
                    <div class="text-body-1 text-center">
                      <router-link to="/privacypolicy">
                        プライバシーポリシー </router-link
                      >及び
                      <router-link to="/terms"> 利用規約 </router-link
                      >に同意して、<br />「お見積書ダウンロード」をクリックして進んでください。
                    </div>
                  </v-card-text>
                </template>
                <template v-slot:action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2"
                      text="お見積書ダウンロード"
                      @click="submit"
                      :disabled="!isValidForm"
                      :isLoading="isLoading"
                    />
                  </v-card-actions>
                </template>
              </BaseFormCard>
            </v-col>
          </v-row>
        </v-flex>
      </v-layout>
    </v-container>
  </v-content>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { appName } from '@/env';
import { QuotationRequestBody } from '@/interfaces/api/info';
import { dispatchPostQuotation } from '@/store/main/actions';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/components/base/BaseButtonText.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import QuotationForm from '@/views/components/views/quotation/QuotationForm.vue';
import { PlanId } from '@/lib/enum';

@Component({
  components: {
    QuotationForm,
    BaseFormCard,
    BaseButtonSubmit,
    BaseButtonText,
  },
})
export default class Login extends Vue {
  public isValidForm: boolean = false;
  public isLoading: boolean = false;
  public userName: string = '';
  public companyName: string = '';
  public email: string = '';
  public phone: string = '';
  public planId: number = PlanId.STARTER.value;
  public appName = appName;

  downloadQuotaion(url: string) {
    const link = document.createElement('a');
    link.download = 'お見積書.pdf';
    link.href = url;
    link.click();
  }

  async submit(): Promise<void> {
    this.isLoading = true;
    try {
      const data: QuotationRequestBody = {
        user_name: this.userName,
        email: this.email,
        phone: this.phone,
        company_name: this.companyName,
        plan_id: this.planId,
      };

      switch (this.planId) {
        case PlanId.STARTER.value:
          this.downloadQuotaion(process.env.VUE_APP_QUOTATION_STARTER);
          break;
        case PlanId.BUSINESS.value:
          this.downloadQuotaion(process.env.VUE_APP_QUOTATION_BUSINESS);
          break;
        case PlanId.ENTERPRISE.value:
          this.downloadQuotaion(process.env.VUE_APP_QUOTATION_ENTERPRISE);
          break;
        default:
          this.downloadQuotaion(process.env.VUE_APP_QUOTATION_STARTER);
      }

      await dispatchPostQuotation(this.$store, { payload: data });
    } catch (e) {
      console.log(e);
    } finally {
      this.isLoading = false;
    }
  }
}
</script>

<style></style>
