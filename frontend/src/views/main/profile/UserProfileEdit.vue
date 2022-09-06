<template>
  <v-container fluid>
    <v-card class="ma-3 pa-3">
      <v-card-title primary-title>
        <div class="headline primary--text">Edit User Profile</div>
      </v-card-title>
      <v-card-text>
        <template>
          <UserProfileEditForm
            :email.sync="email"
            :name.sync="name"
            @update:isValidForm="isValidForm = $event"
          />
        </template>
      </v-card-text>
      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn @click="cancel">Cancel</v-btn>
        <v-btn @click="reset">Reset</v-btn>
        <v-btn
          @click="submit"
          :disabled="!isValidForm"
        >
          Save
        </v-btn>
      </v-card-actions>
    </v-card>
  </v-container>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';
import { Store } from 'vuex';
import { IUserProfileUpdate } from '@/interfaces';
import { readUserProfile } from '@/store/main/getters';
import { dispatchUpdateUserProfile } from '@/store/main/actions';
import UserProfileEditForm from '@/views/components/views/main/profile/UserProfileEditForm';

@Component({
  components: {
    UserProfileEditForm,
  },
})

export default class UserProfileEdit extends Vue {
  public isValidForm = true;
  public name: string = '';
  public email: string = '';

  public created() {
    const userProfile = readUserProfile(this.$store);
    if (userProfile) {
      this.name = userProfile.name;
      this.email = userProfile.email;
    }
  }

  get userProfile() {
    return readUserProfile(this.$store);
  }

  public reset() {
    const userProfile = readUserProfile(this.$store);
    if (userProfile) {
      this.name = userProfile.name;
      this.email = userProfile.email;
    }
  }

  public cancel() {
    // @ts-ignore
    this.$router.back();
  }

  public async submit() {
    const updatedProfile: IUserProfileUpdate = {};
    if (this.name) {
      updatedProfile.name = this.name;
    }
    if (this.email) {
      updatedProfile.email = this.email;
    }
    await dispatchUpdateUserProfile(this.$store, updatedProfile);
    // @ts-ignore
    this.$router.push('/main/profile');
  }
}
</script>
