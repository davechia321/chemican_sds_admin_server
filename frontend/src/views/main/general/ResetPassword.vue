<template>
  <v-content class="temporary-main">
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <BaseFormCard header="パスワードを変更">
            <template v-slot:content>
              <v-card-text>
                <ResetPasswordForm
                  :password.sync="password"
                  :passwordComfirmation.sync="passwordComfirmation"
                  @update:isValidForm="isValidForm = $event"
                />
              </v-card-text>
            </template>
            <template v-slot:action>
              <v-card-actions>
                <BaseButtonSubmit
                  class="px-2 mb-2"
                  text="パスワードを変更"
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
import router from '@/router';
import { store } from '@/store/index';
import { dispatchResetPassword } from '@/store/main/actionsMain';
import { commitAddNotification } from '@/store/main/mutations';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import ResetPasswordForm from '@/views/components/views/resetPassword/ResetPasswordForm.vue';
import { onMounted, ref } from 'vue';

const isValidForm = ref<boolean>(false);
const isLoading = ref<boolean>(false);
const password = ref<string>('');
const passwordComfirmation = ref<string>('');

const reset = (): void => {
  password.value = '';
  passwordComfirmation.value = '';
  // @ts-ignore
  this.$validator.reset();
};

const cancel = (): void => {
  router.push({ name: 'top' });
};

const checkToken = () => {
  const token = router.currentRoute.query.token as string;
  if (!token) {
    commitAddNotification(store, {
      content:
        '必要なトークンがセットされていません。再度パスワードの再発行を行ってください。',
      color: 'error',
    });

    router.push({ name: 'passwordRecovery' });
  } else {
    return token;
  }
};

const submit = async (): Promise<void> => {
  if (isValidForm) {
    const token = checkToken();
    if (token) {
      await dispatchResetPassword(store, {
        token,
        password: password.value,
      });

      router.push({ name: 'top' });
    }
  }
};

onMounted(() => {
  checkToken();
});
</script>
