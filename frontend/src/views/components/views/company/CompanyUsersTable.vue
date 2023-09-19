<template>
  <v-simple-table class="table-content">
    <thead>
      <tr>
        <th class="text-left">氏名</th>
        <th class="text-left">Email</th>
        <th class="text-left">部署名</th>
        <th class="text-left">役職</th>
        <th class="text-left">電話番号</th>
        <th class="text-left">作成日</th>
        <th class="text-left"></th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="(user, index) in users" :key="user.email">
        <td>
          <v-tooltip v-if="user.isActive" bottom>
            <template v-slot:activator="{ on, attrs }">
              <v-icon color="primary" v-bind="attrs" v-on="on" small>
                mdi-account-check
              </v-icon>
            </template>
            <span>アクティベート済みのユーザー</span>
          </v-tooltip>
          <v-tooltip v-else bottom>
            <template v-slot:activator="{ on, attrs }">
              <v-icon color="error" v-bind="attrs" v-on="on" small>
                mdi-alert
              </v-icon>
            </template>
            <span>アカウント登録完了が必要です</span>
          </v-tooltip>

          {{ `${user.lastName}${user.middleName}${user.firstName}` }}
        </td>
        <td>{{ user.email }}</td>
        <td>{{ user.department }}</td>
        <td>{{ user.position }}</td>
        <td>{{ user.phone }}</td>
        <td>{{ formatDate(user.createdAt) }}</td>
        <td class="d-flex justify-end">
          <v-dialog
            v-if="!isMyAccount(user.email) && !user.isActive"
            :value="user.activationDialog"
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
                    color="primary"
                    v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                    @click="openActivationDialog(index)"
                    v-bind="{
                      ...tooltipActivator.attrs,
                      ...dialogActivator.attrs,
                    }"
                  >
                    <v-icon>mdi-account-sync</v-icon>
                  </v-btn>
                </template>
                <span>このユーザーにアカウント登録完了メールを再送信する</span>
              </v-tooltip>
            </template>

            <v-card>
              <v-card-title class="text-h5 lighten-2">
                アカウント登録完了用メールを再送信しますか？
              </v-card-title>

              <v-card-text>
                「送信する」をクリックすると、以下のメールアドレスにアカウント登録完了用のメールが送信されます。<br />
                <br />
                氏名:
                {{ `${user.lastName} ${user.middleName} ${user.firstName}`
                }}<br />
                Email: {{ user.email }}<br />
                <br />
                ※ 送信後は24時間以内にアカウント登録完了を完了してください。<br />
              </v-card-text>

              <v-divider></v-divider>

              <v-card-actions>
                <v-spacer></v-spacer>
                <v-btn
                  color="cancel"
                  text
                  @click="closeActivationDialog(index)"
                >
                  キャンセル
                </v-btn>
                <v-btn
                  color="primary"
                  text
                  @click="
                    regenerateActivationMail(user.email),
                      closeActivationDialog(index)
                  "
                >
                  送信する
                </v-btn>
              </v-card-actions>
            </v-card>
          </v-dialog>
          <v-dialog
            v-if="!isMyAccount(user.email)"
            :value="user.dialog"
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
                    @click="openDialog(index)"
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
                <v-btn color="primary" text @click="closeDialog(index)">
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
import { User } from '@/views/composables/main/general/useUser';

const props = defineProps({
  users: {
    type: Array as PropType<Array<User>>,
    default: () => [],
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'deleteCompanyUser', email: string): void;
  (e: 'regenerateActivationMail', email: string): void;
  (e: 'update:users', users: Array<User>): void;
}>();

const formatDate = (dateTime: string): string => {
  return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日');
};

const isMyAccount = (email: string): boolean => {
  const myEmail = readUserProfile(store)['email'];
  return myEmail == email;
};

const deleteCompanyUser = (email: string): void => {
  emits('deleteCompanyUser', email);
};

const regenerateActivationMail = (email: string): void => {
  emits('regenerateActivationMail', email);
};

const openDialog = (index: number): void => {
  const newUsers = [...props.users];
  newUsers[index].dialog = true;

  emits('update:users', newUsers);
};

const closeDialog = (index: number): void => {
  const newUsers = [...props.users];
  newUsers[index].dialog = false;

  emits('update:users', newUsers);
};

const openActivationDialog = (index: number): void => {
  const newUsers = [...props.users];
  newUsers[index].activationDialog = true;

  emits('update:users', newUsers);
};

const closeActivationDialog = (index: number): void => {
  const newUsers = [...props.users];
  newUsers[index].activationDialog = false;

  emits('update:users', newUsers);
};
</script>
