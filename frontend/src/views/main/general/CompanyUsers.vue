<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-dialog v-model="dialog" width="500" :retain-focus="false">
        <template v-slot:activator="dialogActivator">
          <v-tooltip bottom>
            <template v-slot:activator="tooltipActivator">
              <v-btn
                class="ml-5 custom-form-item"
                outlined
                v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                v-bind="{
                  ...tooltipActivator.attrs,
                  ...dialogActivator.attrs,
                }"
              >
                <v-icon left>mdi-plus</v-icon>
                メンバーを追加する
              </v-btn>
            </template>
            <span>同じ企業のメンバーを招待します</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2">
            ユーザーを招待
          </v-card-title>
          <v-card-text>
            <CompanyUserForm
              :email.sync="newUserForm.email"
              :firstName.sync="newUserForm.firstName"
              :lastName.sync="newUserForm.lastName"
              :middleName.sync="newUserForm.middleName"
              :department.sync="newUserForm.department"
              :position.sync="newUserForm.position"
              :phone.sync="newUserForm.phone"
              @update:isValidForm="isValidForm = $event"
            />
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="dialog = false">
              キャンセル
            </v-btn>
            <v-btn color="primary" text @click="createCompanyUser">
              作成する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
    <div class="d-flex flex-column">
      <CompanyUsersTable
        @deleteCompanyUser="deleteCompanyUser"
        @regenerateActivationMail="postRegenerateActivationMail"
        :users.sync="users"
        :isLoading="isLoading"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue';

import CompanyUserForm from '@/views/components/views/company/CompanyUserForm.vue';
import CompanyUsersTable from '@/views/components/views/company/CompanyUsersTable.vue';
import { useUserComposable } from '@/views/composables/main/general/useUser';

const {
  dialog,
  isValidForm,
  isLoading,
  users,
  newUserForm,
  regenerateActivationMail,
  getCompanyUser,
  createCompanyUser,
  deleteCompanyUser,
} = useUserComposable();

const postRegenerateActivationMail = async (email: string): Promise<void> => {
  await regenerateActivationMail({
    email: email
  });
};

onMounted(async () => {
  await getCompanyUser();
});
</script>
