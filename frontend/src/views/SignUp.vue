<template>
  <v-content>
    <v-container fluid fill-height>
      <v-layout align-center justify-center>
        <v-flex xs12 sm8 md4>
          <v-card class="elevation-12">
            <v-toolbar dark color="primary">
              <v-toolbar-title>{{appName}}</v-toolbar-title>
              <v-spacer></v-spacer>
            </v-toolbar>
            <v-card-text>
              <SignUpForm
                :email.sync="email"
                :userName.sync="userName"
                :companyName.sync="companyName"
                :password.sync="password"
                @update:isValidForm="isValidForm = $event"
              />
              <div v-if="loginError">
                <v-alert :value="loginError" transition="fade-transition" type="error">
                  Incorrect email or password
                </v-alert>
              </div>
              <v-flex class="caption text-xs-right">
                <router-link to="/login">ログインはこちら</router-link>
              </v-flex>
            </v-card-text>
            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn @click.prevent="submit" :disabled="!isValidForm">
                登録
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-flex>
      </v-layout>
    </v-container>
  </v-content>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';
import { api } from '@/api';
import SignUpForm from '@/views/components/views/signup/SignUpForm.vue';
import { SignUpFormData } from '@/views/components/views/signup/SignUpForm';
import { appName } from '@/env';
import { readLoginError } from '@/store/main/getters';
import { dispatchSignUp } from '@/store/main/actions';
import { required, isComfirmed } from '@/lib/rule';

@Component({
  components: {
    SignUpForm,
  },
})

export default class Login extends Vue {
  public isValidForm: boolean = false;
  public userName: string = '';
  public companyName: string = '';
  public email: string = '';
  public password: string = '';
  public appName = appName;
  
  public rules = {
    required: required,
    isComfirmed: isComfirmed,
  };

  public get loginError() {
    return readLoginError(this.$store);
  }

  public async submit (): Promise<void> {
    const data: SignUpFormData = {
        name: this.userName,
        email: this.email,
        password: this.password,
        company_name: this.companyName,
    }
    await dispatchSignUp(this.$store, data);
  }
}
</script>

<style>
</style>
