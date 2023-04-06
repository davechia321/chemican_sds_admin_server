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
                ホワイトリストIPアドレスを追加する
              </v-btn>
            </template>
            <span>アクセスを許可するIPアドレスを追加します。</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2">
            ホワイトリストIPアドレスを追加
          </v-card-title>
          <v-card-text>
            <CompanyWhitelistIpForm
              :ip_address.sync="ip_address"
              :name.sync="name"
              :client_ip="client_ip"
              @update:isValidForm="isValidForm = $event"
            />
          </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="dialog = false">
              キャンセル
            </v-btn>
            <v-btn color="primary" text @click="createCompanyWhitelistIp">
              作成する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
    <div class="d-flex flex-row fill-height">
      <v-card class="mt-2" color="secondary" outlined width="100%">
        <v-card-text>
          <div class="text-body1 text-left my-2">
            <v-icon large color="black">mdi-information</v-icon>
            ホワイトリストIPアドレス登録時の注意事項
          </div>
          <ul>
            <li>
              ホワイトリストIPアドレスが登録されていない場合、全てのIPアドレスからのアクセスが許可されます。
            </li>
            <li>
              ホワイトリストIPアドレスが登録されている場合、登録されているIPアドレスからのアクセスのみが許可されます。
            </li>
            <li>
              名前変更したい場合は、一度IPアドレスを削除して、再登録時に名前を設定してください。
            </li>
          </ul>
          <div class="text-body1 text-left my-5">
            詳細は<router-link :to="{ name: 'help' }">ヘルプページ</router-link
            >をご確認ください。
          </div>
        </v-card-text>
      </v-card>
    </div>
    <div class="d-flex flex-column">
      <CompanyWhitelistIpsTable
        @deleteCompanyWhitelistIp="deleteCompanyWhitelistIp"
        :whitelist_ips="whitelist_ips"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';

import { CompanyWhitelistIpCreateRequestBody } from '@/interfaces/api/general/company';
import { store } from '@/store/index';
import {
dispatchCreateCompanyWhitelistIp,
dispatchDeleteCompanyWhitelistIp,
dispatchGetClientIp,
dispatchGetCompanyWhitelistIp,
} from '@/store/main/actionsMain';
import { readCompany } from '@/store/main/getters';
import CompanyWhitelistIpForm from '@/views/components/views/company/CompanyWhitelistIpForm.vue';
import CompanyWhitelistIpsTable, {
WhitelistIp,
} from '@/views/components/views/company/CompanyWhitelistIpsTable.vue';

const dialog = ref<boolean>(false);
const isValidForm = ref<boolean>(false);
const ip_address = ref<string>('');
const name = ref<string>('');
const whitelist_ips = ref<Array<WhitelistIp>>([]);
const client_ip = ref<string>('');

const resetForm = (): void => {
  ip_address.value = '';
  name.value = '';
};

const getCompanyWhitelistIp = async (): Promise<void> => {
  whitelist_ips.value.splice(0);

  const response = await dispatchGetCompanyWhitelistIp(store, {
    companyId: readCompany(store)['uuid'],
  });
  if (response) {
    whitelist_ips.value.push(
      ...response.data.map((x) => {
        return {
          ip_address: x.ip_address,
          name: x.name,
          created_at: x.created_at,
        };
      })
    );
  }
};

const createCompanyWhitelistIp = async (): Promise<void> => {
  dialog.value = false;

  const form: CompanyWhitelistIpCreateRequestBody = {
    ip_address: ip_address.value,
    name: name.value,
  };

  await dispatchCreateCompanyWhitelistIp(store, {
    payload: form,
    companyId: readCompany(store)['uuid'],
  });
  await getCompanyWhitelistIp();
  resetForm();
};

const deleteCompanyWhitelistIp = async (ip_address: string): Promise<void> => {
  dialog.value = false;

  await dispatchDeleteCompanyWhitelistIp(store, {
    companyId: readCompany(store)['uuid'],
    ip_address: ip_address,
  });
  await getCompanyWhitelistIp();
};

const getClientIp = async (): Promise<void> => {

  const response = await dispatchGetClientIp(store, {});
  if (response) {
    client_ip.value = response.data['ip_address'];
  }
};

onMounted(async () => {
  await getCompanyWhitelistIp();
  await getClientIp();
});
</script>
