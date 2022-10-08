<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-column">
      <CompanyEditForm
        :name.sync="company.name"
        :phone.sync="company.phone"
        :planId="company.plan_id"
        :subscribedAt="company.subscribed_at"
        :renewedAt="company.renewed_at"
        :isValidForm.sync="isValidForm"
        @update:isValidForm="isValidForm = $event"
      />
    </div>
    <div class="d-flex flex-column">
      <v-col cols="12" md="6" lg="4" xl="3">
        <v-row>
          <BaseButtonSubmit
            text="更新する"
            @click="updateCompany"
            :disabled="!isValidForm"
          />
        </v-row>
      </v-col>
    </div>
  </div>
</template>

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import {
  dispatchGetCompany,
  dispatchUpdateCompany,
} from '@/store/main/actions';
import { readCompany } from '@/store/main/getters';
import CompanyEditForm from '@/views/components/views/client/company/CompanyEditForm.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';

@Component({
  components: {
    CompanyEditForm,
    BaseButtonSubmit,
  },
})
export default class User extends Vue {
  public isValidForm: boolean = false;
  public company = { ...readCompany(this.$store) };

  async updateCompany() {
    const form = {
      name: this.company.name,
      phone: this.company.phone,
    };
    await dispatchUpdateCompany(this.$store, {
      params: {
        companyId: this.company.uuid,
      },
      payload: form,
    });
    await dispatchGetCompany(this.$store, { companyId: this.company.uuid });
  }
}
</script>
