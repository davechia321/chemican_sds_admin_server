<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-column">
      <UserProfileEditForm
        :email.sync="email"
        :name.sync="name"
        @update:isValidForm="isValidForm = $event"
      />
    </div>
    <div class="d-flex flex-column">
      <v-col cols="12" md="6" lg="4" xl="3">
        <v-row>
          <BaseButtonSubmit text="更新する" @click="updateUser" />
        </v-row>
      </v-col>
    </div>
  </div>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import {
  dispatchGetUserProfile,
  dispatchUpdateUserProfile,
} from '@/store/main/actions';
import { readUserProfile } from '@/store/main/getters';
import UserProfileEditForm from '@/views/components/views/main/profile/UserProfileEditForm.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';

@Component({
  components: {
    UserProfileEditForm,
    BaseButtonSubmit,
  },
})
export default class User extends Vue {
  public isValidForm: boolean = false;
  public name: string = readUserProfile(this.$store).name;
  public email: string = readUserProfile(this.$store).email;

  async updateUser() {
    const updatedProfile = {
      name: this.name,
      email: this.email,
    };

    await dispatchUpdateUserProfile(this.$store, updatedProfile);
    await dispatchGetUserProfile(this.$store);
  }

  async mounted() {
    await dispatchGetUserProfile(this.$store);
  }
}
</script>
