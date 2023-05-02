<template>
  <v-content class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <BaseFormCard header="ログイン">
            <template v-slot:content>
              <v-card-text>
                <LoginForm
                  :email.sync="email"
                  :password.sync="password"
                  @update:isValidForm="isValidForm = $event"
                />
              </v-card-text>
            </template>
            <template v-slot:action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2"
                  text="ログイン"
                  @click="submit"
                  :disabled="!isValidForm"
                  :isLoading="isLoading"
                />
              </v-card-actions>
              <v-card-actions>
                <BaseButtonText
                  class="mt-2"
                  color="primary"
                  text="パスワード等を忘れた方はこちら"
                  @click="$router.push({ name: 'passwordRecovery' })"
                />
              </v-card-actions>
            </template>
          </BaseFormCard>
          <div class="font-weight-bold text-center my-4">
            アカウントをお持ちでない方は
          </div>
          <BaseButtonSubmit
            class="px-2"
            text="新規登録(無料)"
            @click="$router.push({ name: 'signUp' })"
          />
        </v-flex>
      </v-layout>
    </v-container>
  </v-content>
</template>

<script setup lang="ts">
import { store } from '@/store/index';
import { ref } from 'vue';

import { dispatchLogIn } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/components/base/BaseButtonText.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import LoginForm from '@/views/components/views/login/LoginForm.vue';

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const email = ref<string>('');
const password = ref<string>('');

const submit = async (): Promise<void> => {
  isLoading.value = true;

  try {
    const data = {
      username: email.value,
      password: password.value,
    };

    await dispatchLogIn(store, data);
  } catch (e) {
    console.log(e);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
