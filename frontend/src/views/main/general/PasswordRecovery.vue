<template>
  <v-content class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <BaseFormCard header="パスワード再発行">
            <template v-slot:content>
              <v-card-text>
                <PasswordRecoveryForm
                  :email.sync="email"
                  @update:isValidForm="isValidForm = $event"
                />
              </v-card-text>
            </template>
            <template v-slot:action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2 mb-2"
                  text="パスワードを再発行"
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
import { ref } from 'vue';

import { store } from '@/store/index';
import { dispatchPasswordRecovery } from '@/store/main/actionsMain';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import PasswordRecoveryForm from '@/views/components/views/passwordRecovery/PasswordRecoveryForm.vue';

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const email = ref<string>('');

const submit = async (): Promise<void> => {
  try {
    isLoading.value = true;

    const data = { username: email.value };

    await dispatchPasswordRecovery(store, data);
  } catch (e) {
    console.log(e);
  } finally {
    isLoading.value = false;
  }
};
</script>

<style></style>
