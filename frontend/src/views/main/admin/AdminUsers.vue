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
              :name.sync="name"
              :email.sync="email"
              :roleId.sync="roleId"
              :companyId.sync="companyId"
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
              @click="createUser"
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
              :companyName.sync="newCompany.companyName"
              :password.sync="newCompany.password"
              :passwordComfirmation.sync="newCompany.passwordComfirmation"
              :planId.sync="newCompany.planId"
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
              @click="createCompany"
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
              :isValidForm.sync="isValidEditForm"
              :name.sync="user.name"
              :email.sync="user.email"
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
              @click="updateUser"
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
        @getUser="getUser($event), openUserEditDialog()"
        @deleteUser="deleteUser"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref, reactive } from 'vue';
import { store } from '@/store/index';

import {
  dispatchAdminCreateUser,
  dispatchAdminUpdateUser,
  dispatchAdminDeleteUser,
  dispatchAdminGetCompanies,
  dispatchAdminGetUsers,
  dispatchAdminCreateCompany,
} from '@/store/main/actionsAdmin';

import {
  AdminCreateUserRequestBody,
  AdminUpdateUserRequestBody,
} from '@/interfaces/api/admin/user';
import {
  AdminGetCompaniesResponseUnit,
  AdminCreateCompanyRequestBody,
} from '@/interfaces/api/admin/company';
import { RoleId, PlanId } from '@/lib/enum';
import AdminUserForm from '@/views/components/views/dashboard/AdminUserForm.vue';
import AdminUserTable, {
  User,
} from '@/views/components/views/dashboard/AdminUserTable.vue';
import { FormItem } from '@/interfaces/lib/model';
import SignUpForm, {
  CompanyForm,
} from '@/views/components/views/company/AdminCompanyForm.vue';

const dialog = ref<boolean>(false);
const createCompanyDialog = ref<boolean>(false);
const editUserDialog = ref<boolean>(false);
const isValidForm = ref<boolean>(false);
const isValidCompanyForm = ref<boolean>(false);
const isValidEditForm = ref<boolean>(false);
const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const name = ref<string>('');
const email = ref<string>('');
const roleId = ref<number>(RoleId.DEFAULT.value);
const companyId = ref<string>('');
const users = ref<Array<User>>([]);
const newCompany = reactive<CompanyForm>({
  email: '',
  userName: '',
  companyName: '',
  password: '',
  planId: PlanId.FREE.value,
  passwordComfirmation: '',
});
const user = reactive<User>({
  uuid: '',
  name: '',
  email: '',
  companyId: '',
  roleId: RoleId.DEFAULT.value,
  dialog: false,
  company: {
    uuid: '',
    name: '',
  },
});
const companyList = ref<Array<FormItem>>([]);

const openUserEditDialog = () => {
  editUserDialog.value = true;
};

const closeUserEditDialog = () => {
  editUserDialog.value = false;
};

const closeCompanyCreateDialog = () => {
  createCompanyDialog.value = false;
};

const resetForm = () => {
  name.value = '';
  email.value = '';
  companyId.value = '';
  roleId.value = RoleId.DEFAULT.value;
};

const resetCompanyForm = () => {
  newCompany.email = '';
  newCompany.userName = '';
  newCompany.companyName = '';
  newCompany.password = '';
  newCompany.passwordComfirmation = '';
  newCompany.planId = PlanId.FREE.value;
};

const getCompanies = async (): Promise<void> => {
  companyList.value.splice(0);

  const res = await dispatchAdminGetCompanies(store);
  if (res && res.data) {
    companyList.value = [
      ...res.data.map((x: AdminGetCompaniesResponseUnit) => {
        return {
          value: x.uuid,
          text: x.name,
        };
      }),
    ];
  }
};

const getUsers = async (): Promise<void> => {
  users.value.splice(0);

  const res = await dispatchAdminGetUsers(store, {
    page: page.value - 1,
    limit: limit.value,
  });
  if (res && res.data) {
    total.value = res.data.total;
    users.value = [
      ...res.data.users.map((x) => {
        return {
          uuid: x.uuid,
          name: x.name,
          email: x.email,
          companyId: x.company_id,
          roleId: x.role_id,
          dialog: false,
          company: {
            uuid: x.company.uuid,
            name: x.company.name,
          },
        };
      }),
    ];
  }
};

const createUser = async (): Promise<void> => {
  dialog.value = false;

  const form: AdminCreateUserRequestBody = {
    name: name.value,
    email: email.value,
    company_id: companyId.value,
    role_id: roleId.value,
  };

  await dispatchAdminCreateUser(store, {
    payload: form,
  });
  await getUsers();
  resetForm();
};

const createCompany = async (): Promise<void> => {
  closeCompanyCreateDialog();

  const form: AdminCreateCompanyRequestBody = {
    name: newCompany.userName,
    email: newCompany.email,
    password: newCompany.password,
    company_name: newCompany.companyName,
    plan_id: newCompany.planId,
  };

  await dispatchAdminCreateCompany(store, form);
  await getUsers();
  resetCompanyForm();
};

const updateUser = async (): Promise<void> => {
  closeUserEditDialog();

  const form: AdminUpdateUserRequestBody = {
    name: user.name,
    email: user.email,
    company_id: user.companyId,
    role_id: user.roleId,
  };

  await dispatchAdminUpdateUser(store, {
    userId: user.uuid,
    payload: form,
  });
  await getUsers();
};

const getUser = (e: User): void => {
  user.uuid = e.uuid;
  user.name = e.name;
  user.email = e.email;
  user.companyId = e.companyId;
  user.roleId = e.roleId;
  user.dialog = e.dialog;
  user.company.uuid = e.company.uuid;
  user.company.name = e.company.name;
};

const deleteUser = async (userId: string): Promise<void> => {
  dialog.value = false;
  await dispatchAdminDeleteUser(store, { userId: userId });

  await getUsers();
};

onMounted(async (): Promise<void> => {
  await getUsers();
  getCompanies();
});
</script>
