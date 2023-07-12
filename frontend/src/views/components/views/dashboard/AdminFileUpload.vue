<template>
  <div class="col sds-list-table">
    <v-card class="mt-2" color="secondary" outlined width="100%">
      <v-card-text>
        <div class="text-body1 text-left my-2">
          <v-icon large color="black">mdi-information</v-icon>
          データ登録について
        </div>
        <div v-if="!!companyFile.uuid" class="ma-5">
          <div>ID：{{ companyFile.id }}</div>
          <div>
            PDF名：<span
              class="primary--text text-decoration-underline"
              style="cursor: pointer"
              @click="
                emits(
                  'downloadSds',
                  companyFile.uuid,
                  companyFile.company_id,
                  companyFile.name
                )
              "
              ><v-icon class="mr-3">mdi-file-document-outline</v-icon
              >{{ companyFile.name }}</span
            >
          </div>
          <div>
            担当者名：
            {{
              companyFile.assistant_logs.length
                ? companyFile.assistant_logs[0].user.name
                : ''
            }}
          </div>
          <div>
            ステータス：{{
              StatusId.fromStatusId(companyFile.status_id).adminText
            }}
          </div>
          <div>作業開始日：{{ formatToDate(companyFile.created_at) }}</div>
          <div>
            作業締切：<span
              :class="remainingDateWarning(companyFile.created_at)"
              >{{ remainingDate(companyFile.created_at) }}</span
            >
          </div>
        </div>
      </v-card-text>
      <v-card-text
        ><p class="font-weight-bold">過去の再仕分けコメント</p>
        <table>
          <thead>
            <tr>
              <th class="text-left" style="width: 150px">日時</th>
              <th class="text-left" style="width: 150px">名前</th>
              <th class="text-left" style="width: 500px">コメント</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="assortLog in assortLogs" :key="assortLog.id">
              <td>{{ formatToDate(assortLog.created_at) }}</td>
              <td>{{ assortLog.user.name }}</td>
              <td v-html="formatToHtml(assortLog.comment)"></td>
            </tr>
          </tbody>
        </table>
      </v-card-text>
      <v-card-text
        ><p class="font-weight-bold">過去のダブルチェックコメント</p>
        <table>
          <thead>
            <tr>
              <th class="text-left" style="width: 150px">日時</th>
              <th v-if="readIsAdmin(store)" class="text-left" style="width: 150px">名前</th>
              <th class="text-left" style="width: 500px">コメント</th>
            </tr>
          </thead>
          <tbody>
            <tr v-for="crossCheckComment in crossCheckComments" :key="crossCheckComment.id">
              <td>{{ formatToDate(crossCheckComment.created_at) }}</td>
              <td v-if="readIsAdmin(store)">{{ crossCheckComment.user.name }}</td>
              <td v-html="formatToHtml(crossCheckComment.comment)"></td>
            </tr>
          </tbody>
        </table>
      </v-card-text>
    </v-card>
  </div>
</template>

<script setup lang="ts">
import { StatusId } from '@/lib/enum';
import {
  formatToDate,
  remainingDate,
  remainingDateWarning,
  formatToHtml,
} from '@/lib/formatter';
import { CompanySds } from '@/views/components/views/dashboard/CompanySdsTable.vue';
import { readIsAdmin } from '@/store/main/getters';
import { store } from '@/store/index';

defineProps({
  uploadAreaShow: {
    type: Boolean,
    default: true,
  },
  companyFile: {
    type: Object as () => CompanySds,
    default: () => ({
      uuid: '',
      id: 0,
      country: '',
      name: '',
      note: '',
      company_id: '',
      status_id: 0,
      user_id: '',
      timestamp: 0,
      published_at: '',
      created_at: '',
      updated_at: '',
      deleted_at: '',
    }),
  },
  assortLogs: {
    type: Array as () => Array<AssortLog>,
    default: () => ([] as Array<AssortLog>),
  },
  crossCheckComments: {
    type: Array as () => Array<CrossCheckComment>,
    default: () => ([] as Array<CrossCheckComment>),
  },
});
const templateUrl = process.env.VUE_APP_UPLOAD_EXCEL_TEMPLATE;

const emits = defineEmits<{
  (e: 'update:files', d: Array<File>): void;
  (e: 'uploadAreaShowToggle'): void;
  (e: 'postExcel'): void;
  (e: 'updateSection8'): void;
  (e: 'downloadSds', sdsId: string, companyId: string, fileName: string): void;
}>();
</script>
