<template>
  <v-container fluid>
    <v-card class="ma-3 pa-3">
      <v-card-title primary-title>
        <div class="headline primary--text">Create User</div>
      </v-card-title>
      <v-card-text>
        <template>
          <v-form v-model="valid" ref="form" lazy-validation>
            <v-text-field
              label="Full Name"
              v-model="fullName"
              required
            ></v-text-field>
            <v-text-field
              label="E-mail"
              type="email"
              v-model="email"
              v-validate="'required|email'"
              data-vv-name="email"
              :error-messages="errors.collect('email')"
              required
            ></v-text-field>
            <div class="subheading secondary--text text--lighten-2">
              User is superuser
              <span v-if="isSuperuser">(currently is a superuser)</span
              ><span v-else>(currently is not a superuser)</span>
            </div>
            <v-checkbox label="Is Superuser" v-model="isSuperuser"></v-checkbox>
            <div class="subheading secondary--text text--lighten-2">
              User is active <span v-if="isActive">(currently active)</span
              ><span v-else>(currently not active)</span>
            </div>
            <v-checkbox label="Is Active" v-model="isActive"></v-checkbox>
            <v-layout align-center>
              <v-flex>
                <v-text-field
                  type="password"
                  ref="password"
                  label="Set Password"
                  data-vv-name="password"
                  data-vv-delay="100"
                  v-validate="{ required: true }"
                  v-model="password1"
                  :error-messages="errors.first('password')"
                >
                </v-text-field>
                <v-text-field
                  type="password"
                  label="Confirm Password"
                  data-vv-name="password_confirmation"
                  data-vv-delay="100"
                  data-vv-as="password"
                  v-validate="{ required: true, confirmed: 'password' }"
                  v-model="password2"
                  :error-messages="errors.first('password_confirmation')"
                >
                </v-text-field>
              </v-flex>
            </v-layout>
          </v-form>
        </template>
      </v-card-text>
      <v-card-actions>
        <v-spacer></v-spacer>
        <v-btn @click="cancel">Cancel</v-btn>
        <v-btn @click="reset">Reset</v-btn>
        <v-btn @click="submit" :disabled="!valid"> Save </v-btn>
      </v-card-actions>
    </v-card>
  </v-container>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';

import { store } from '@/store/index';
import router from '@/router';
import { dispatchCreateUser } from '@/store/admin/actions';

const valid = ref<boolean>(false);
const fullName = ref<string>('');
const email = ref<string>('');
const isActive = ref<boolean>(true);
const isSuperuser = ref<boolean>(false);
const setPassword = ref<boolean>(false);
const password1 = ref<string>('');
const password2 = ref<string>('');
const form = ref<any | null>(null);

const reset = (): void => {
  password1.value = '';
  password2.value = '';
  fullName.value = '';
  email.value = '';
  isActive.value = true;
  isSuperuser.value = false;
  form.value.reset();
};

const cancel = (): void => {
  router.back()
};

const submit = async (): Promise<void> => {
  if (form.value.validateAll()) {
    const updatedProfile = {
      email: email.value,
      name: fullName.value,
      password: password1.value,
      is_active: isActive.value,
    };

    // @ts-ignore
    await dispatchCreateUser(store, updatedProfile);
    router.push({ name: 'adminUsers' });
  }
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
