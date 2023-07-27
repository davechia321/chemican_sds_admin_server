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
            <span>メンバーを招待します</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2">
            ユーザーを招待
          </v-card-title>
          <v-card-text>
            <AdminUserForm
              :isValidForm.sync="isValidForm"
              :firstName.sync="newUser.firstName"
              :lastName.sync="newUser.lastName"
              :middleName.sync="newUser.middleName"
              :email.sync="newUser.email"
              :roleId.sync="newUser.roleId"
              :companyId.sync="newUser.companyId"
              :department.sync="newUser.department"
              :position.sync="newUser.position"
              :phone.sync="newUser.phone"
              :password.sync="newUser.password"
              :passwordComfirmation.sync="newUser.passwordComfirmation"
              :users.sync="users"
              :companyList="companyList"
            />
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="dialog = false">
              キャンセル
            </v-btn>
            <v-btn
              color="primary"
              :disabled="!isValidForm"
              text
              @click="postCreateUser"
            >
              作成する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>

      <v-dialog v-model="createCompanyDialog" width="500" :retain-focus="false">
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
                企業を作成する
              </v-btn>
            </template>
            <span>企業を作成します</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2">
            企業を作成(作成後はメールは送信されません)
          </v-card-title>
          <v-card-text>
            <SignUpForm
              :email.sync="newCompany.email"
              :userName.sync="newCompany.userName"
              :firstName.sync="newCompany.firstName"
              :lastName.sync="newCompany.lastName"
              :middleName.sync="newCompany.middleName"
              :companyName.sync="newCompany.companyName"
              :password.sync="newCompany.password"
              :passwordComfirmation.sync="newCompany.passwordComfirmation"
              :planId.sync="newCompany.planId"
              :department.sync="newCompany.department"
              :position.sync="newCompany.position"
              :phone.sync="newCompany.phone"
              :isValidForm.sync="isValidCompanyForm"
            />
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="closeCompanyCreateDialog">
              キャンセル
            </v-btn>
            <v-btn
              color="primary"
              :disabled="!isValidCompanyForm"
              text
              @click="postCreateCompany"
            >
              作成する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>

      <v-dialog v-model="editUserDialog" width="500" :retain-focus="false">
        <v-card>
          <v-card-title class="text-h5 lighten-2">
            ユーザーデータを修正
          </v-card-title>
          <v-card-text>
            <AdminUserForm
              isUpdateForm
              :isValidForm.sync="isValidEditForm"
              :firstName.sync="user.firstName"
              :lastName.sync="user.lastName"
              :middleName.sync="user.middleName"
              :email.sync="user.email"
              :department.sync="user.department"
              :position.sync="user.position"
              :phone.sync="user.phone"
              :roleId.sync="user.roleId"
              :companyId.sync="user.companyId"
              :companyList="companyList"
            />
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="closeUserEditDialog">
              キャンセル
            </v-btn>
            <v-btn
              color="primary"
              :disabled="!isValidEditForm"
              text
              @click="postUpdateUser"
            >
              更新する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
    <div class="d-flex flex-column">
      <AdminUserTable
        :users="users"
        :itemsPerPage.sync="limit"
        :page.sync="page"
        :total="total"
        @fetchUsers="getUsers"
        @getUser="bindUser($event), openUserEditDialog()"
        @deleteUser="postDeleteUser"
        @regenerateActivationMail="postRegenerateActivationMail"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted } from 'vue';

import AdminUserForm from '@/views/components/views/dashboard/AdminUserForm.vue';
import AdminUserTable from '@/views/components/views/dashboard/AdminUserTable.vue';
import SignUpForm from '@/views/components/views/company/AdminCompanyForm.vue';
import { useUserComposable } from '@/views/composables/main/admin/useUser';
import { useCompanyComposable } from '@/views/composables/main/admin/useCompany';

const {
  dialog,
  total,
  isValidForm,
  isValidEditForm,
  page,
  limit,
  newUser,
  user,
  users,
  editUserDialog,
  openUserEditDialog,
  closeUserEditDialog,
  createUser,
  updateUser,
  bindUser,
  getUsers,
  regenerateActivationMail,
  deleteUser,
} = useUserComposable();

const {
  createCompanyDialog,
  isValidCompanyForm,
  companyList,
  newCompany,
  closeCompanyCreateDialog,
  createCompany,
  getCompanies,
} = useCompanyComposable();

const postRegenerateActivationMail = async (email: string): Promise<void> => {
  await regenerateActivationMail({
    email: email
  });
};

const postCreateCompany = async (): Promise<void> => {
  await createCompany();
  await getUsers();
  await getCompanies();
};

const postCreateUser = async (): Promise<void> => {
  await createUser();
  await getUsers();
};

const postUpdateUser = async (): Promise<void> => {
  await updateUser();
  await getUsers();
};

const postDeleteUser = async (userId: string): Promise<void> => {
  await deleteUser(userId);
  await getUsers();
};

onMounted(async (): Promise<void> => {
  getUsers();
  getCompanies();
});
</script>
