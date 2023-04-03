<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-column">
      <UserProfileEditForm
        :isValidForm.sync="isValidForm"
        :email.sync="user.email"
        :firstName.sync="user.first_name"
        :lastName.sync="user.last_name"
        :middleName.sync="user.middle_name"
        :phone.sync="user.phone"
        :department.sync="user.department"
        :position.sync="user.position"
        @update:isValidForm="isValidForm = $event"
      />
    </div>
    <div class="d-flex flex-column">
      <v-col cols="12" md="6" lg="4" xl="3">
        <v-row>
          <BaseButtonSubmit
            text="更新する"
            @click="updateUser"
            :disabled="!isValidForm"
            :isLoading="isLoading"
          />
        </v-row>
      </v-col>
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue';
import { store } from '@/store/index';

import { dispatchGetUserProfile } from '@/store/main/actionsMain';
import UserProfileEditForm from '@/views/components/views/main/profile/UserProfileEditForm.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
import { useUserComposable } from '@/views/composables/main/general/useUser';

const { isValidForm, isLoading, user, updateUser } = useUserComposable();
onMounted(async (): Promise<void> => {
  await dispatchGetUserProfile(store);
});
</script>
