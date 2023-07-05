<template>
  <div id="app">
    <v-app>
      <v-main v-if="loggedIn === null">
        <v-container fill-height>
          <v-layout align-center justify-center>
            <v-flex>
              <div class="text-xs-center">
                <div class="headline my-5">Loading...</div>
                <v-progress-circular
                  size="100"
                  indeterminate
                  color="primary"
                ></v-progress-circular>
              </div>
            </v-flex>
          </v-layout>
        </v-container>
      </v-main>
      <router-view
        @exportToExcel="exportToExcel"
        @logout="logout"
        :isExporting.sync="isExporting"
        :exportDialog.sync="exportDialog"
        v-else
      />
      <BaseNotificationsManager />
    </v-app>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { StatusId } from '@/lib/enum';
import { store } from '@/store/index';
import {
  dispatchGetCompanySdsesAsExcel,
  dispatchUserLogOut,
} from '@/store/main/actionsMain';
import { readIsLoggedIn } from '@/store/main/getters';
import { commitAddNotification } from '@/store/main/mutations';
import BaseNotificationsManager from '@/views/components/base/BaseNotificationsManager.vue';

const loggedIn = () => {
  return readIsLoggedIn(store);
};

const logout = async (): Promise<void> => {
  await dispatchUserLogOut(store);
};

const isExporting = ref(false);
const exportDialog = ref(false);

const exportToExcel = async (): Promise<void> => {
  isExporting.value = true;
  const res = await dispatchGetCompanySdsesAsExcel(store, {
    companyId: store.state.main.company.uuid,
    statusIdList: [
      StatusId.SECOND_CHECK_DONE.value,
      StatusId.PROCESSED.value,
      StatusId.COMPLETED.value,
    ],
  });
  if (res && res.data) {
    commitAddNotification(store, {
      content:
        'エクスポートを受け付けました。お客様のメールアドレスにエクセルファイルへのURLが記載されたメールが届きますので、そちらのURLからEXCELファイルをダウンロードしてください。データ出力には最大で60分程度かかる可能性があります',
      color: 'success',
    });
  }
  isExporting.value = false;
  exportDialog.value = false;

  return;
};
</script>
