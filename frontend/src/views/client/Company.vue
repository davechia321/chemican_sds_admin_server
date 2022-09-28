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
              :password.sync="password"
              :passwordComfirmation.sync="passwordComfirmation"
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

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import {
  dispatchGetCompanyUser,
  dispatchCreateCompanyUser,
  dispatchDeleteCompanyUser,
} from '@/store/main/actions';
import { readCompany } from '@/store/main/getters';

import CompanyUsersTable from '@/views/components/views/client/company/CompanyUsersTable.vue';
import { User } from '@/views/components/views/client/company/CompanyUsersTable.vue';
import CompanyUserForm from '@/views/components/views/client/company/CompanyUserForm.vue';
import { CompanyUserCreateRequestBody } from '@/interfaces/api/company';

@Component({
  components: {
    CompanyUsersTable,
    CompanyUserForm,
  },
})
export default class Company extends Vue {
  public dialog = false;
  public isValidForm: boolean = false;
  public name: string = '';
  public email: string = '';
  public password: string = '';
  public passwordComfirmation: string = '';
  public users: Array<User> = [];

  resetForm() {
    this.name = '';
    this.email = '';
    this.password = '';
    this.passwordComfirmation = '';
  }

  async getCompanyUser() {
    this.users.splice(0);

    const response = await dispatchGetCompanyUser(this.$store, {
      companyId: readCompany(this.$store)['uuid'],
    });
    if (response) {
      this.users.push(
        ...response.data.map((x) => {
          return {
            name: x.name,
            email: x.email,
            createdAt: x.created_at,
          };
        })
      );
    }
  }

  async createCompanyUser() {
    this.dialog = false;

    const form: CompanyUserCreateRequestBody = {
      name: this.name,
      email: this.email,
      password: this.password,
    };

    await dispatchCreateCompanyUser(this.$store, {
      payload: form,
      companyId: readCompany(this.$store)['uuid'],
    });
    await this.getCompanyUser();
    this.resetForm();
  }

  async deleteCompanyUser(email: string) {
    this.dialog = false;

    await dispatchDeleteCompanyUser(this.$store, {
      companyId: readCompany(this.$store)['uuid'],
      email: email,
    });
    await this.getCompanyUser();
  }

  async mounted() {
    await this.getCompanyUser();
  }
}
</script>
