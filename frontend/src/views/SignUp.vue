<template>
  <v-content>
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">無料登録</div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5">
              <v-img src="/img/mock.jpeg" aspect-ratio="1.4" contain />
              <div class="text-body-1 text-center">
                無料プランでは、SDSスキャン機能をxxxx枚までお試しいただけます
              </div>
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center">
                以下のフォームを入力してください。<br />
                登録後、すぐにお使いいただけます
              </div>
              <BaseFormCard header="無料登録フォーム">
                <template v-slot:content>
                  <v-card-text>
                    <SignUpForm
                      :email.sync="email"
                      :userName.sync="userName"
                      :companyName.sync="companyName"
                      :password.sync="password"
                      @update:isValidForm="isValidForm = $event"
                    />
                    <div class="text-body-1 text-center">
                      <router-link to="/privacypolicy">
                        プライバシーポリシー </router-link
                      >及び
                      <router-link to="/terms"> 利用規約 </router-link
                      >に同意して、<br />「SDS
                      OCRを無料で使う」をクリックして進んでください。
                    </div>
                  </v-card-text>
                </template>
                <template v-slot:action>
                  <v-card-actions>
                    <BaseButtonSubmit
                      class="px-2"
                      text="登録してSDS OCRを無料で使う"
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
import { dispatchSignUp } from '@/store/main/actions';
import { readLoginError } from '@/store/main/getters';
import SignUpForm from '@/views/components/views/signup/SignUpForm.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/components/base/BaseButtonText.vue';

@Component({
  components: {
    SignUpForm,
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
  public password: string = '';
  public appName = appName;

  public get loginError() {
    return readLoginError(this.$store);
  }

  async submit(): Promise<void> {
    this.isLoading = true;
    try {
      const data = {
        name: this.userName,
        email: this.email,
        password: this.password,
        company_name: this.companyName,
      };
      await dispatchSignUp(this.$store, data);
    } catch (e) {
      console.log(e);
    } finally {
      this.isLoading = false;
    }
  }
}
</script>

<style></style>
