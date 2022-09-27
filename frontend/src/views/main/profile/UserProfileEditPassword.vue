<template>
  <v-container fluid>
    <v-card class="ma-3 pa-3">
      <v-card-title primary-title>
        <div class="headline primary--text">Set Password</div>
      </v-card-title>
      <v-card-text>
        <template>
          <div class="my-3">
            <div class="subheading secondary--text text--lighten-2">User</div>
            <div
              class="title primary--text text--darken-2"
              v-if="userProfile.name"
            >
              {{ userProfile.name }}
            </div>
            <div class="title primary--text text--darken-2" v-else>
              {{ userProfile.email }}
            </div>
          </div>
          <UserProfileEditPasswordForm
            :password.sync="password"
            :passwordComfirmation.sync="passwordComfirmation"
            @update:isValidForm="isValidForm = $event"
          />
        </template>
      </v-card-text>
      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn @click="cancel">Cancel</v-btn>
        <v-btn @click="reset">Reset</v-btn>
        <v-btn @click="submit" :disabled="!isValidForm"> Save </v-btn>
      </v-card-actions>
    </v-card>
  </v-container>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';
import { IUserProfileUpdate } from '@/interfaces';
import { readUserProfile } from '@/store/main/getters';
import { dispatchUpdateUserProfile } from '@/store/main/actions';
import UserProfileEditPasswordForm from '@/views/components/views/main/profile/UserProfileEditPasswordForm.vue';

@Component({
  components: {
    UserProfileEditPasswordForm,
  },
})
export default class UserProfileEditPassword extends Vue {
  public isValidForm: boolean = false;
  public password = '';
  public passwordComfirmation = '';

  get userProfile() {
    return readUserProfile(this.$store);
  }

  public reset() {
    this.password = '';
    this.passwordComfirmation = '';
    // @ts-ignore
    this.$validator.reset();
  }

  public cancel() {
    // @ts-ignore
    this.$router.back();
  }

  public async submit() {
    // @ts-ignore
    if (await this.$validator.validateAll()) {
      const updatedProfile: IUserProfileUpdate = {};
      updatedProfile.password = this.password;
      await dispatchUpdateUserProfile(this.$store, updatedProfile);
      // @ts-ignore
      this.$router.push('/main/profile');
    }
  }
}
</script>
