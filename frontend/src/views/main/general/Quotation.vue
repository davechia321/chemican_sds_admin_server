<template>
  <v-content class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">ケミカン見積書ダウンロード</div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5" align-self="center">
              <v-img src="/img/quotation.png" aspect-ratio="1.4" contain />
              <div class="text-body-1 text-center mt-3">
                ケミカンのお見積書をダウンロードすることができます。
              </div>
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center">
                入力されたメールアドレスに、<br />
                見積書をお送りいたします。
              </div>
              <BaseFormCard
                header="「3分でわかるケミカン」の資料をダウンロード"
              >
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

<script setup lang="ts">
import { store } from '@/store/index';
import { ref } from 'vue';

import { QuotationRequestBody } from '@/interfaces/api/general/info';
import { PlanId } from '@/lib/enum';
import { dispatchPostQuotation } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import QuotationForm from '@/views/components/views/quotation/QuotationForm.vue';

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const userName = ref<string>('');
const companyName = ref<string>('');
const email = ref<string>('');
const phone = ref<string>('');
const planId = ref<number>(PlanId.STARTER.value);

const submit = async (): Promise<void> => {
  isLoading.value = true;
  try {
    const data: QuotationRequestBody = {
      user_name: userName.value,
      email: email.value,
      phone: phone.value,
      company_name: companyName.value,
      plan_id: planId.value,
    };

    await dispatchPostQuotation(store, { payload: data });
  } catch (e) {
    console.log(e);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
