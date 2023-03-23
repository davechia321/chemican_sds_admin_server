<template>
  <v-simple-table class="table-content">
    <thead>
      <tr>
        <th class="text-left">氏名</th>
        <th class="text-left">Email</th>
        <th class="text-left">作成日</th>
        <th class="text-left"></th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="user in users" :key="user.email">
        <td>{{ user.name }}</td>
        <td>{{ user.email }}</td>
        <td>{{ formatDate(user.createdAt) }}</td>
        <td>
          <v-dialog
            v-if="!isMyAccount(user.email)"
            v-model="dialog"
            width="500"
            :retain-focus="false"
          >
            <template v-slot:activator="dialogActivator">
              <v-tooltip bottom>
                <template v-slot:activator="tooltipActivator">
                  <v-btn
                    class="ma-2"
                    icon
                    x-small
                    color="error"
                    v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                    v-bind="{
                      ...tooltipActivator.attrs,
                      ...dialogActivator.attrs,
                    }"
                  >
                    <v-icon>mdi-delete</v-icon>
                  </v-btn>
                </template>
                <span>このユーザーを削除</span>
              </v-tooltip>
            </template>

            <v-card>
              <v-card-title class="text-h5 lighten-2">
                ユーザーを削除しますか？
              </v-card-title>

              <v-card-text> この操作は取り消すことができません </v-card-text>

              <v-divider></v-divider>

              <v-card-actions>
                <v-btn
                  color="error"
                  text
                  @click="deleteCompanyUser(user.email)"
                >
                  削除する
                </v-btn>
                <v-spacer></v-spacer>
                <v-btn color="primary" text @click="dialog = false">
                  キャンセル
                </v-btn>
              </v-card-actions>
            </v-card>
          </v-dialog>
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { PropType, ref } from 'vue';
import { DateTime } from 'luxon';

import { store } from '@/store/index';
import { readUserProfile } from '@/store/main/getters';

export interface User {
  name: string;
  email: string;
  createdAt: string;
}

defineProps({
  users: {
    type: Array as PropType<Array<User>>,
    default: () => [],
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'deleteCompanyUser', email: string): void;
}>();

const formatDate = (dateTime: string): string => {
  return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日');
};

const dialog = ref<boolean>(false);
const isMyAccount = (email: string): boolean => {
  const myEmail = readUserProfile(store)['email'];
  return myEmail == email;
};

const deleteCompanyUser = (email: string): void => {
  dialog.value = false;
  emits('deleteCompanyUser', email);
};
</script>
