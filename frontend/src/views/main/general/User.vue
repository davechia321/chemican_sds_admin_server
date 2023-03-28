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

<script setup lang="ts">
import { onMounted, ref } from 'vue';
import { store } from '@/store/index';

import {
  dispatchGetUserProfile,
  dispatchUpdateUserProfile,
} from '@/store/main/actionsMain';
import { readUserProfile } from '@/store/main/getters';
import UserProfileEditForm from '@/views/components/views/main/profile/UserProfileEditForm.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';

const isValidForm = ref<boolean>(false);
const name = ref<string>(readUserProfile(store).name);
const email = ref<string>(readUserProfile(store).email);

const updateUser = async (): Promise<void> => {
  const updatedProfile = {
    name: name.value,
    email: email.value,
  };

  await dispatchUpdateUserProfile(store, updatedProfile);
  await dispatchGetUserProfile(store);
};

onMounted(async (): Promise<void> => {
  await dispatchGetUserProfile(store);
});
</script>
