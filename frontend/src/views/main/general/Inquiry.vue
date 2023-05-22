<template>
  <v-content class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">ケミカン資料ダウンロード</div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5" align-self="center">
              <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
            </v-col>
            <v-col cols="10" md="5">
              <div class="text-body-1 text-center">
                入力されたメールアドレスに、<br />
                資料をお送りいたします。
              </div>
              <BaseFormCard
                header="「3分でわかるケミカン」の資料をダウンロード"
              >
                <template v-slot:content>
                  <v-card-text>
                    <InquryForm
                      :isValidForm.sync="isValidForm"
                      :email.sync="email"
                      :firstName.sync="firstName"
                      :lastName.sync="lastName"
                      :middleName.sync="middleName"
                      :companyName.sync="companyName"
                      :phone.sync="phone"
                      :department.sync="department"
                      :position.sync="position"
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
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import InquryForm from '@/views/components/views/inqury/InquryForm.vue';

import { useInquiryComposable } from '@/views/composables/main/general/useInquiry';

const {
  isValidForm,
  isLoading,
  firstName,
  lastName,
  middleName,
  phone,
  department,
  position,
  companyName,
  email,
  submit,
} = useInquiryComposable();
</script>

<style></style>
