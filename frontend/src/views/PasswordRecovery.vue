<template>
  <v-content>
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

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { appName } from '@/env';
import { dispatchPasswordRecovery } from '@/store/main/actions';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import BaseFormCard from '@/views/components/base/BaseFormCard.vue';

import PasswordRecoveryForm from '@/views/components/views/passwordRecovery/PasswordRecoveryForm.vue';

@Component({
  components: {
    BaseButtonSubmit,
    BaseFormCard,
    PasswordRecoveryForm,
  },
})
export default class Login extends Vue {
  public isValidForm: boolean = false;
  public isLoading: boolean = false;
  public email: string = '';
  public appName = appName;

  public async submit() {
    try {
      this.isLoading = true;

      const data = { username: this.email };

      await dispatchPasswordRecovery(this.$store, data);
    } catch (e) {
      console.log(e);
    } finally {
      this.isLoading = false;
    }
  }
}
</script>

<style></style>
