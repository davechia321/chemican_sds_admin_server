<template>
  <v-content>
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">
            ケミカン SDS-OCR資料ダウンロード
          </div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5" align-self="center">
              <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
              <div class="text-body-1 text-center">
                ケミカン SDS-OCRに関する疑問を解決！
              </div>
              <div class="text-body-1 text-center">
                ・ご利用方法<br />
                ・料金<br />
              </div>
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center">
                入力されたメールアドレスに、<br />
                資料をお送りいたします。
              </div>
              <BaseFormCard header="利用検討ガイドダウンロード">
                <template v-slot:content>
                  <v-card-text>
                    <InquryForm
                      :email.sync="email"
                      :userName.sync="userName"
                      :companyName.sync="companyName"
                      :phone.sync="phone"
                      @update:isValidForm="isValidForm = $event"
                    />
                    <div class="text-body-1 text-center">
                      <router-link to="/privacypolicy">
                        プライバシーポリシー </router-link
                      >及び
                      <router-link to="/terms"> 利用規約 </router-link
                      >に同意して、<br />「資料請求」をクリックして進んでください。
                    </div>
                  </v-card-text>
                </template>
                <template v-slot:action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2"
                      text="資料請求"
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
import { InquiryRequestBody } from '@/interfaces/api/info';
import { dispatchPostInquiry } from '@/store/main/actions';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/components/base/BaseButtonText.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import InquryForm from '@/views/components/views/inqury/InquryForm.vue';

@Component({
  components: {
    InquryForm,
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
  public appName = appName;

  async submit(): Promise<void> {
    this.isLoading = true;
    try {
      const data: InquiryRequestBody = {
        user_name: this.userName,
        email: this.email,
        phone: this.phone,
        company_name: this.companyName,
      };
      await dispatchPostInquiry(this.$store, { payload: data });
    } catch (e) {
      console.log(e);
    } finally {
      this.isLoading = false;
    }
  }
}
</script>

<style></style>
