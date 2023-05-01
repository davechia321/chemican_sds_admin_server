<template>
  <v-content class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex cols="10" xs="10">
          <div class="text-h4 text-center my-2">無料登録</div>
          <v-row class="d-flex justify-center">
            <v-col cols="10" md="5">
              <v-img src="/img/mock.png" aspect-ratio="1.4" contain />
              <div class="text-body-1 text-center">
                フリープランでは、SDSスキャン機能を10枚までお試しいただけます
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
                      :isValidForm.sync="isValidForm"
                      :email.sync="email"
                      :firstName.sync="firstName"
                      :lastName.sync="lastName"
                      :middleName.sync="middleName"
                      :companyName.sync="companyName"
                      :phone.sync="phone"
                      :department.sync="department"
                      :position.sync="position"
                      :password.sync="password"
                      @update:isValidForm="isValidForm = $event"
                    />
                    <div class="text-body-1 text-center">
                      <router-link to="/privacypolicy">
                        プライバシーポリシー </router-link
                      >及び
                      <router-link to="/terms"> 利用規約 </router-link
                      >に同意して、<br />「ケミカンSDS-OCRを無料で使う」をクリックして進んでください。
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

<script setup lang="ts">
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import SignUpForm from '@/views/components/views/signup/SignUpForm.vue';
import { useSignUpComposable } from '@/views/composables/main/general/useSignUp';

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
  password,
  submit,
} = useSignUpComposable();
</script>

<style></style>
