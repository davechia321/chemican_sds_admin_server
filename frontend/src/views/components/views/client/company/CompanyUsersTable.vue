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

<script lang="ts">
import { Component, Vue } from 'vue-property-decorator';

import { readUserProfile } from '@/store/main/getters';

interface User {
  name: string;
  email: string;
  createdAt: number;
}

@Component
export default class CompanyUsersTable extends Vue {
  public users: User[] = [
    {
      name: '柳葉敏郎',
      email: 'f-oda+yanagiba@good-mgr.com',
      createdAt: new Date().getTime(),
    },
    {
      name: '糸柳としお',
      email: 'f-oda+itoyanagi@good-mgr.com',
      createdAt: new Date().getTime(),
    },
    {
      name: '志村けん',
      email: 'f-oda+shimura@good-mgr.com',
      createdAt: new Date().getTime(),
    },
    {
      name: 'いかりや長介',
      email: 'f-oda+ikariya@good-mgr.com',
      createdAt: new Date().getTime(),
    },
    {
      name: '高木ブー',
      email: 'f-oda+takagi@good-mgr.com',
      createdAt: new Date().getTime(),
    },
  ];

  public formatDate = (dateTime: number): string => {
    return new Intl.DateTimeFormat('ja-JP', {
      year: 'numeric',
      month: 'numeric',
      day: 'numeric',
    }).format(new Date(dateTime));
  };

  public dialog = false;
  public isMyAccount = (email: string): boolean => {
    const myEmail = readUserProfile(this.$store)['email'];
    return myEmail == email;
  };

  deleteCompanyUser(email: string) {
    this.dialog = false;
    this.$emit('deleteCompanyUser', email);
  }
}
</script>
