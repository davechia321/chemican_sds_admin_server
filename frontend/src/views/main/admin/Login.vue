<template>
  <v-content>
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

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { appName } from '@/env';
import { dispatchAdminLogIn } from '@/store/main/actions';
import { readLoginError } from '@/store/main/getters';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseButtonText from '@/views/components/base/BaseButtonText.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';
import LoginForm from '@/views/components/views/login/LoginForm.vue';

@Component({
  components: {
    LoginForm,
    BaseFormCard,
    BaseButtonSubmit,
    BaseButtonText,
  },
})
export default class Login extends Vue {
  public isValidForm: boolean = false;
  public isLoading: boolean = false;
  public email: string = '';
  public password: string = '';
  public appName = appName;

  public get loginError() {
    return readLoginError(this.$store);
  }

  async submit() {
    this.isLoading = true;

    try {
      const data = {
        username: this.email,
        password: this.password,
      };

      await dispatchAdminLogIn(this.$store, data);
    } catch (e) {
      console.log(e);
    } finally {
      this.isLoading = false;
    }
  }
}
</script>

<style></style>
