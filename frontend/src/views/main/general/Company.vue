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

<script setup lang="ts">
import { reactive, ref } from 'vue';

import {
  dispatchGetCompany,
  dispatchUpdateCompany,
} from '@/store/main/actionsMain';
import { store } from '@/store/index';
import { readCompany } from '@/store/main/getters';
import CompanyEditForm from '@/views/components/views/company/CompanyEditForm.vue';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';

const isValidForm = ref<boolean>(false);
const company = reactive({ ...readCompany(store) });

const updateCompany = async (): Promise<void> => {
  const form = {
    name: company.name,
    phone: company.phone,
  };
  await dispatchUpdateCompany(store, {
    params: {
      companyId: company.uuid,
    },
    payload: form,
  });
  await dispatchGetCompany(store, { companyId: company.uuid });
};
</script>
