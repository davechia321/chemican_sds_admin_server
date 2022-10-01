<template>
  <v-content>
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <v-card class="elevation-12">
            <v-toolbar dark color="primary">
              <v-toolbar-title
                >{{ appName }} - Password Recovery</v-toolbar-title
              >
            </v-toolbar>
            <v-card-text>
              <p class="subheading">
                A password recovery email will be sent to the registered account
              </p>
              <PasswordRecoveryForm
                :email.sync="email"
                @update:isValidForm="isValidForm = $event"
              />
            </v-card-text>
            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn @click="cancel">Cancel</v-btn>
              <v-btn @click.prevent="submit" :disabled="!isValidForm">
                Recover Password
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-flex>
      </v-layout>
    </v-container>
  </v-content>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { appName } from '@/env';
import { dispatchPasswordRecovery } from '@/store/main/actions';
import PasswordRecoveryForm from '@/views/components/views/passwordRecovery/PasswordRecoveryForm.vue';

@Component({
  components: {
    PasswordRecoveryForm,
  },
})
export default class Login extends Vue {
  public isValidForm: boolean = false;
  public email: string = '';
  public appName = appName;

  public cancel() {
    // @ts-ignore
    this.$router.back();
  }

  public submit() {
    dispatchPasswordRecovery(this.$store, { username: this.email });
  }
}
</script>

<style></style>
