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
              :email.sync="email"
              :name.sync="name"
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
        :users="users"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, onMounted } from 'vue';

import {
  dispatchCreateCompanyUser,
  dispatchDeleteCompanyUser,
  dispatchGetCompanyUser,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import { store } from '@/store/index';
import { CompanyUserCreateRequestBody } from '@/interfaces/api/general/company';
import CompanyUserForm from '@/views/components/views/company/CompanyUserForm.vue';
import CompanyUsersTable, {
  User,
} from '@/views/components/views/company/CompanyUsersTable.vue';

const dialog = ref<boolean>(false);
const isValidForm = ref<boolean>(false);
const name = ref<string>('');
const email = ref<string>('');
const users = ref<Array<User>>([]);

const resetForm = (): void => {
  name.value = '';
  email.value = '';
};

const getCompanyUser = async (): Promise<void> => {
  users.value.splice(0);

  const response = await dispatchGetCompanyUser(store, {
    companyId: readCompany(store)['uuid'],
  });
  if (response) {
    users.value.push(
      ...response.data.map((x) => {
        return {
          name: x.name,
          email: x.email,
          createdAt: x.created_at,
          dialog: false,
        };
      })
    );
  }
};

const createCompanyUser = async (): Promise<void> => {
  dialog.value = false;

  const form: CompanyUserCreateRequestBody = {
    name: name.value,
    email: email.value,
  };

  await dispatchCreateCompanyUser(store, {
    payload: form,
    companyId: readCompany(store)['uuid'],
  });
  await getCompanyUser();
  resetForm();
};

const deleteCompanyUser = async (email: string): Promise<void> => {
  dialog.value = false;

  await dispatchDeleteCompanyUser(store, {
    companyId: readCompany(store)['uuid'],
    email: email,
  });
  await getCompanyUser();
};

onMounted(async () => {
  await getCompanyUser();
});
</script>
