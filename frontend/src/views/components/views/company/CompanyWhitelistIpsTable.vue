<template>
  <v-simple-table class="table-content">
    <thead>
      <tr>
        <th class="text-left">ホワイトリストIPアドレス</th>
        <th class="text-left">名前(管理用)</th>
        <th class="text-left">作成日</th>
        <th class="text-left">削除ボタン</th>
      </tr>
    </thead>
    <tbody>
      <tr v-for="whitelist_ip in whitelist_ips" :key="whitelist_ip.ip_address">
        <td>{{ whitelist_ip.ip_address }}</td>
        <td>{{ whitelist_ip.name }}</td>
        <td>{{ formatDate(whitelist_ip.created_at) }}</td>
        <td>
          <v-dialog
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
                <span>このIPアドレスを削除</span>
              </v-tooltip>
            </template>

            <v-card>
              <v-card-title class="text-h5 lighten-2">
                IPアドレスを削除しますか？
              </v-card-title>

              <v-card-text> この操作は取り消すことができません </v-card-text>

              <v-divider></v-divider>

              <v-card-actions>
                <v-btn
                  color="error"
                  text
                  @click="deleteCompanyWhitelistIp(whitelist_ip.ip_address)"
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
import { DateTime } from 'luxon';
import { PropType, ref } from 'vue';


export interface WhitelistIp {
  ip_address: string;
  name: string;
  created_at: string;
}

defineProps({
  whitelist_ips: {
    type: Array as PropType<Array<WhitelistIp>>,
    default: () => [],
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'deleteCompanyWhitelistIp', ip_address: string): void;
}>();

const formatDate = (dateTime: string): string => {
  return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日');
};

const dialog = ref<boolean>(false);
const deleteCompanyWhitelistIp = (ip_address: string): void => {
  dialog.value = false;
  emits('deleteCompanyWhitelistIp', ip_address);
};
</script>
