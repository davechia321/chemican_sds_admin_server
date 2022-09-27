<template>
  <v-container fluid>
    <v-card class="ma-3 pa-3">
      <v-card-title primary-title>
        <div class="headline primary--text">Dashboard</div>
      </v-card-title>
      <v-card-text>
        <div class="headline font-weight-light ma-5">
          Welcome {{ greetedUser }}
        </div>
      </v-card-text>
      <v-card-actions>
        <v-btn to="/main/profile/view">View Profile</v-btn>
        <v-btn to="/main/profile/edit">Edit Profile</v-btn>
        <v-btn to="/main/profile/password">Change Password</v-btn>
        <v-btn :href="url">支払情報</v-btn>
        <v-btn @click="updateCompanyCancel">退会する</v-btn>
      </v-card-actions>
    </v-card>
  </v-container>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { readUserProfile, readCompany } from '@/store/main/getters';
import {
  dispatchGetCompany,
  dispatchDeleteCompany,
  dispatchGetPaymentMethods,
} from '@/store/main/actions';

@Component
export default class Dashboard extends Vue {
  // @ts-ignore
  public url: string = process.env.VUE_APP_STRIPE_PAYMENT_DASHBOARD_URL;
  get greetedUser() {
    const userProfile = readUserProfile(this.$store);
    if (userProfile) {
      if (userProfile.name) {
        return userProfile.name;
      } else {
        return userProfile.email;
      }
    }
  }

  public async updateCompanyCancel(): Promise<void> {
    await dispatchDeleteCompany(this.$store, {
      companyId: readCompany(this.$store)['uuid'],
    });
  }

  public async getCompany(): Promise<void> {
    await dispatchGetCompany(this.$store, {
      companyId: readUserProfile(this.$store)['company_id'],
    });
  }

  public async getPaymentMethods(): Promise<void> {
    await dispatchGetPaymentMethods(this.$store, {
      customerId: readCompany(this.$store)['customer_id'],
    });
  }

  async mounted() {
    await this.getCompany();
    await this.getPaymentMethods();
  }
}
</script>
