<template>
  <v-content>
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <v-card class="elevation-12">
            <v-toolbar dark color="primary">
              <v-toolbar-title>{{appName}} - Reset Password</v-toolbar-title>
            </v-toolbar>
            <v-card-text>
              <p class="subheading">Enter your new password below</p>
              <UserProfileEditPasswordForm
                :password.sync="password"
                :passwordComfirmation.sync="passwordComfirmation"
                @update:isValidForm="isValidForm = $event"
              />
            </v-card-text>
            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn @click="cancel">Cancel</v-btn>
              <v-btn @click="reset">Clear</v-btn>
              <v-btn @click="submit" :disabled="!isValidForm">
                Save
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
import { commitAddNotification } from '@/store/main/mutations';
import { dispatchResetPassword } from '@/store/main/actions';
import UserProfileEditPasswordForm from '@/views/components/views/main/profile/UserProfileEditPasswordForm.vue';

@Component({
  components: {
    UserProfileEditPasswordForm,
  },
})

export default class ResetPassword extends Vue {
  public isValidForm: boolean = false;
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
    this.$router.push('/');
  }

  public checkToken() {
    // @ts-ignore
    const token = (this.$router.currentRoute.query.token as string);
    if (!token) {
      commitAddNotification(this.$store, {
        content: 'No token provided in the URL, start a new password recovery',
        color: 'error',
      });
      // @ts-ignore
      this.$router.push('/recover-password');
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
          password: this.password
        });
        // @ts-ignore
        this.$router.push('/');
      }
    }
  }
}
</script>
