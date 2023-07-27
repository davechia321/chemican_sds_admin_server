<template>
  <div>
    <v-data-table
      class="shades transparent"
      :headers="headers"
      :items="users"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      @update:page="updatePage($event), fetchUsers()"
      @update:items-per-page="updateItemsPerPage($event), fetchUsers()"
      @click:row="getUser"
      :footer-props="footerProps"
      multi-sort
      style="cursor: pointer"
    >
      <template v-slot:item.name="{ item }">
        <v-tooltip v-if="item.isActive" bottom>
          <template v-slot:activator="{ on, attrs }">
            <v-icon
              color="primary"
              v-bind="attrs"
              v-on="on"
              small
            > 
              mdi-account-check
            </v-icon>
          </template>
          <span>アクティベート済みのユーザー</span>
        </v-tooltip>
        <v-tooltip v-else bottom>
          <template v-slot:activator="{ on, attrs }">
            <v-icon
              color="error"
              v-bind="attrs"
              v-on="on"
              small
            > 
              mdi-alert
            </v-icon>
          </template>
          <span>アカウントのアクティベーションが必要です</span>
        </v-tooltip>

        {{ `${item.lastName}${item.middleName}${item.firstName}` }}
      </template>
      <template v-slot:item.email="{ item }">
        {{ item.email }}
      </template>
      <template v-slot:item.companyName="{ item }">
        {{ item.company.name }}
      </template>
      <template v-slot:item.role="{ item }">
        {{ RoleId.fromRoleId(item.roleId).text }}
      </template>
      <template v-slot:item.action="{ item }">
        <v-dialog
          v-if="!isMyAccount(item.email) && !item.isActive"
          v-model="item.activationDialog"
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
                  v-bind="{
                    ...tooltipActivator.attrs,
                    ...dialogActivator.attrs,
                  }"
                >
                  <v-icon>mdi-account-sync</v-icon>
                </v-btn>
              </template>
              <span>このユーザーにアクティベーションメールを再送信する</span>
            </v-tooltip>
          </template>

          <v-card>
            <v-card-title class="text-h5 lighten-2">
              アクティベーション用メールを再送信しますか？
            </v-card-title>

            <v-card-text>
              「送信する」をクリックすると、以下のメールアドレスにアクティベーション用のメールが送信されます。<br>
              <br>
              企業: {{ item.company.name }}<br>
              氏名: {{ `${item.lastName} ${item.middleName} ${item.firstName}` }}<br>
              Email: {{ item.email }}<br>
              <br>
              ※ 送信後は24時間以内にアクティベーションを完了してください。<br>
            </v-card-text>

            <v-divider></v-divider>

            <v-card-actions>
              <v-spacer></v-spacer>
              <v-btn color="cancel" text @click="closeActivationDialog(item)">
                キャンセル
              </v-btn>
              <v-btn
                color="primary"
                text
                @click="regenerateActivationMail(item.email), closeActivationDialog(item)"
              >
                送信する
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>

        <v-dialog
          v-if="!isMyAccount(item.uuid)"
          v-model="item.dialog"
          width="500"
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
              このユーザーを削除しますか？
            </v-card-title>

            <v-card-text>
              氏名: {{ item.name }}
              この操作は取り消すことができません
            </v-card-text>

            <v-divider></v-divider>

            <v-card-actions>
              <v-btn color="error" text @click="deleteUser(item.uuid)">
                削除する
              </v-btn>
              <v-spacer></v-spacer>
              <v-btn color="primary" text @click="closeDialog(item)">
                キャンセル
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
      </template>
    </v-data-table>
  </div>
</template>

<script setup lang="ts">
import { store } from '@/store/index';

import { RoleId } from '@/lib/enum';
import { readUserProfile } from '@/store/main/getters';
import { User } from '@/views/composables/main/admin/useUser';

const props = defineProps({
  total: {
    type: Number,
    default: 1,
  },
  page: {
    type: Number,
    default: 1,
  },
  itemsPerPage: {
    type: Number,
    default: 50,
  },
  users: {
    type: Array,
    required: true,
    default: () => [],
  },
});
const isMyAccount = (uuid: string): boolean => {
  const myUuid = readUserProfile(store)['uuid'];
  return uuid == myUuid;
};

const emits = defineEmits<{
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchUsers'): void;
  (e: 'getUser', user: User): void;
  (e: 'deleteUser', userId: string): void;
  (e: 'regenerateActivationMail', email: string): void;
}>();

const updatePage = (e: number) => {
  emits('update:page', e);
};

const updateItemsPerPage = (e: number) => {
  emits('update:itemsPerPage', e);
};

const fetchUsers = () => {
  emits('fetchUsers');
};

const getUser = (e: User) => {
  emits('getUser', e);
};

const deleteUser = (e: string) => {
  emits('deleteUser', e);
};

const regenerateActivationMail = (email: string) => {
  emits('regenerateActivationMail', email);
};

const closeDialog = (item: User) => {
  item.dialog = false;
};

const closeActivationDialog = (item: User) => {
  item.activationDialog = false;
};

const headers = [
  { text: '氏名', value: 'name', sortable: true },
  { text: 'E-mail', value: 'email', sortable: true },
  { text: '所属', value: 'companyName', sortable: true },
  { text: '権限', value: 'role', sortable: true },
  { text: '', value: 'action', align: 'right' },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
};
</script>
