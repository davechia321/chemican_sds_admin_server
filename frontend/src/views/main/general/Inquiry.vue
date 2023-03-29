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

<script setup lang="ts">
import { ref } from 'vue';
import { store } from '@/store/index';

import { InquiryRequestBody } from '@/interfaces/api/general/info';
import { dispatchPostInquiry } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import InquryForm from '@/views/components/views/inqury/InquryForm.vue';

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const userName = ref<string>('');
const companyName = ref<string>('');
const email = ref<string>('');
const phone = ref<string>('');

const submit = async (): Promise<void> => {
  isLoading.value = true;
  try {
    const data: InquiryRequestBody = {
      user_name: userName.value,
      email: email.value,
      phone: phone.value,
      company_name: companyName.value,
    };
    await dispatchPostInquiry(store, { payload: data });
  } catch (e) {
    console.log(e);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
