<template>
  <v-content class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <BaseFormCard header="ログイン（SDS管理）">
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
            </template>
          </BaseFormCard>
        </v-flex>
      </v-layout>
    </v-container>
  </v-content>
</template>

<script setup lang="ts">
import { computed, ref } from 'vue';

import { store } from '@/store/index';
import { dispatchAdminLogIn } from '@/store/main/actionsAdmin';
import { readLoginError } from '@/store/main/getters';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import LoginForm from '@/views/components/views/login/LoginForm.vue';

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const email = ref<string>('');
const password = ref<string>('');

const loginError = computed((): any => {
  return readLoginError(store);
});

const submit = async (): Promise<void> => {
  isLoading.value = true;

  try {
    const data = {
      username: email.value,
      password: password.value,
    };
    await dispatchAdminLogIn(store, data);
  } catch (e) {
    console.log(e);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
