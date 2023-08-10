<template>
  <div>
    <v-data-table
      class="shades transparent"
      :headers="headers"
      :items="dynamicLists"
      :items-per-page="itemsPerPage"
      :page="page"
      :server-items-length="total"
      @update:page="updatePage($event), fetchDynamicLists()"
      @update:items-per-page="updateItemsPerPage($event), fetchDynamicLists()"
      @click:row="getDynamicList"
      :footer-props="footerProps"
      multi-sort
      style="cursor: pointer"
    >
      <template v-slot:item.name="{ item }">
        {{ `${item.created_at}` }}
      </template>
      <template v-slot:item.name="{ item }">
        {{ `${item.company.name}` }}
      </template>
      <template v-slot:item.name="{ item }">
        {{ `${item.name}` }}
      </template>
      <template v-slot:item.email="{ item }">
        {{ item.description }}
      </template>
      <template v-slot:item.companyName="{ item }">
        {{ item.query }}
      </template>
      <template v-slot:item.action="{ item }">
        <v-dialog
          v-model="item.activationDialog"
          width="500"
          :retain-focus="false"
        >
          <v-card>
            <v-card-title class="text-h5 lighten-2">
              アクティベーション用メールを再送信しますか？
            </v-card-title>

            <v-card-text>
              「送信する」をクリックすると、以下のメールアドレスにアクティベーション用のメールが送信されます。<br />
              <br />
              企業: {{ item.company.name }}<br />
              氏名: {{ `${item.lastName} ${item.middleName} ${item.firstName}`
              }}<br />
              Email: {{ item.email }}<br />
              <br />
              ※ 送信後は24時間以内にアクティベーションを完了してください。<br />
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
                @click="
                  regenerateActivationMail(item.email),
                    closeActivationDialog(item)
                "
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
              <div>
                企業名:
                {{ item.company.name }} この操作は取り消すことができません
              </div>
              <div>動的リスト名： {{ item.name }}</div>
            </v-card-text>

            <v-divider></v-divider>

            <v-card-actions>
              <v-btn color="error" text @click="deleteDynamicList(item.id)">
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

export interface dynamicList {
  id: number;
  name: string;
  description: string;
  query: string;
  created_at: string;
  company: {
    name: string;
  };
}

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
  dynamicLists: {
    type: Array,
    required: true,
    default: () => [],
  },
});
const emits = defineEmits<{
  (e: 'update:page', page: number): void;
  (e: 'update:itemsPerPage', itemsPerPage: number): void;
  (e: 'fetchDynamicLists'): void;
  (e: 'getUser', dynamicList: dynamicList): void;
  (e: 'deleteUser', dynamicListId: number): void;
}>();

const updatePage = (e: number) => {
  emits('update:page', e);
};

const updateItemsPerPage = (e: number) => {
  emits('update:itemsPerPage', e);
};

const fetchDynamicLists = () => {
  emits('fetchDynamicLists');
};

const getDynamicList = (e: dynamicList) => {
  emits('getDynamicList', e);
};

const deleteDynamicList = (e: number) => {
  emits('deleteDynamicList', e);
};

const closeDialog = (item: User) => {
  item.dialog = false;
};

const closeActivationDialog = (item: User) => {
  item.activationDialog = false;
};

const headers = [
  { text: '作成日', value: 'created_at', sortable: true },
  { text: '企業名', value: 'companyName', sortable: true },
  { text: '動的リスト名', value: 'name', sortable: true },
  { text: '説明', value: 'description', sortable: true },
  { text: 'クエリ', value: 'query', sortable: true },
  { text: '', value: 'action', align: 'right' },
];

const footerProps = {
  'items-per-page-options': [50, 100, 200],
};
</script>
