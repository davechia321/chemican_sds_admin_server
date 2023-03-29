<template>
  <v-content>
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
import { ref } from 'vue';
import { store } from '@/store/index';

import { dispatchSignUp } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import SignUpForm from '@/views/components/views/signup/SignUpForm.vue';

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const userName = ref<string>('');
const companyName = ref<string>('');
const email = ref<string>('');
const password = ref<string>('');

const submit = async (): Promise<void> => {
  isLoading.value = true;
  try {
    const data = {
      name: userName.value,
      email: email.value,
      password: password.value,
      company_name: companyName.value,
    };
    await dispatchSignUp(store, data);
  } catch (e) {
    console.log(e);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
