<template>
  <v-content>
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

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { appName } from '@/env';
import { dispatchResetPassword } from '@/store/main/actions';
import { commitAddNotification } from '@/store/main/mutations';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import ResetPasswordForm from '@/views/components/views/resetPassword/ResetPasswordForm.vue';

@Component({
  components: {
    BaseButtonSubmit,
    BaseFormCard,
    ResetPasswordForm,
  },
})
export default class ResetPassword extends Vue {
  public isValidForm: boolean = false;
  public isLoading: boolean = false;
  public appName = appName;
  public password = '';
  public passwordComfirmation = '';

  public mounted() {
    this.checkToken();
  }

  public reset() {
    this.password = '';
    this.passwordComfirmation = '';
    // @ts-ignore
    this.$validator.reset();
  }

  public cancel() {
    // @ts-ignore
    this.$router.push({ name: 'top' });
  }

  public checkToken() {
    // @ts-ignore
    const token = this.$router.currentRoute.query.token as string;
    if (!token) {
      commitAddNotification(this.$store, {
        content: 'No token provided in the URL, start a new password recovery',
        color: 'error',
      });
      // @ts-ignore
      this.$router.push({ name: 'passwordRecovery' });
    } else {
      return token;
    }
  }

  public async submit() {
    // @ts-ignore
    if (await this.$validator.validateAll()) {
      const token = this.checkToken();
      if (token) {
        await dispatchResetPassword(this.$store, {
          token,
          password: this.password,
        });
        // @ts-ignore
        this.$router.push({ name: 'top' });
      }
    }
  }
}
</script>
