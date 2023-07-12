<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row-reverse">
        <v-btn
          class="ml-5 custom-form-item"
          outlined
          :disabled="isLoadingSdses"
          @click="resetSearchForm(), resetPagenation(), fetchSdses()"
        >
          リセット
        </v-btn>

        <v-btn
          class="ml-5 custom-form-item"
          outlined
          :disabled="isLoadingSdses"
          @click="resetPagenation(), fetchSdses()"
        >
          検索する
        </v-btn>
        <SdsSearchForm
          :keywordList.sync="keywordList"
          :disabled="isLoadingSdses"
          @change="resetPagenation(), fetchSdses()"
        />
      </div>
      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <AdminCompanySdsTableBeforeStartCrossCheck
            class="mt-2"
            :itemsPerPage.sync="limit"
            :page.sync="page"
            :total="total"
            :safetyDataSheets="sdses"
            :isLoading="isLoadingSdses"
            @fetchItems="fetchSdses"
            @downloadSds="downloadSds"
            @startOfWork="startOfWork"
            @fetchSdsCrossCheckComments="fetchSdsCrossCheckComments"
          />
        </div>
      </div>
      <div class="col">
        <template>
          <v-row justify="center">
            <v-dialog v-model="dialogShow" persistent max-width="560">
              <v-card>
                <v-card-title class="text-h5"
                  >ダブルチェックを開始してもよろしいですか？</v-card-title
                >
                <v-card-text>
                  <v-simple-table>
                    <template v-slot:default>
                      <thead>
                        <tr>
                          <th class="text-left">ID</th>
                          <th class="text-left">PDF名</th>
                          <th class="text-left">作業締切（残日数）</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr v-if="PdfToWorkWith">
                          <td>{{ PdfToWorkWith.id }}</td>
                          <td>{{ PdfToWorkWith.name }}</td>
                          <td>{{ PdfToWorkWith.remainingDate }}</td>
                        </tr>
                      </tbody>
                    </template>
                  </v-simple-table>
                </v-card-text>
                <v-card-text
                  ><p class="font-weight-bold">過去のダブルチェックコメント</p>
                  <table>
                    <thead>
                      <tr>
                        <th class="text-left" style="width: 250px">日時</th>
                        <th v-if="readIsAdmin(store)" class="text-left" style="width: 250px">名前</th>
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
                <v-card-actions>
                  <v-spacer></v-spacer>
                  <v-btn
                    color="green darken-1"
                    text
                    @click="
                      dialogShow = false;
                      resetCrossCheckComments();"
                  >
                    キャンセル
                  </v-btn>
                  <v-btn
                    color="green darken-1"
                    text
                    @click="
                      dialogShow = false;
                      updateSds(PdfToWorkWith.uuid);
                      resetCrossCheckComments();
                    "
                  >
                    ダブルチェックを開始する
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
          </v-row>
        </template>
      </div>
    </div>
  </v-main>
</template>

<script setup lang="ts">
import { PdfItem } from '@/interfaces/model/admin/pdf_type';
import { Sds } from '@/interfaces/model/admin/sds';
import { StatusId } from '@/lib/enum';
import { store } from '@/store/index';
import {
  dispatchAdminGetSdsPdf,
  dispatchGetAdminSdses,
  dispatchUpdateAdminSdsCrossCheckingStart,
  dispatchAdminGetSdsCrossCheckComments,
} from '@/store/main/actionsAdmin';
import AdminCompanySdsTableBeforeStartCrossCheck from '@/views/components/views/dashboard/AdminCompanySdsTableBeforeStartCrossCheck.vue';
import SdsSearchForm from '@/views/components/views/dashboard/SdsSearchForm.vue';
import { onMounted, ref } from 'vue';
import { formatToDate, omitString, formatToHtml } from '@/lib/formatter';
import { readIsAdmin } from '@/store/main/getters';

const sdses = ref<Sds[]>([]);
const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const keywordList = ref<Array<string>>([]);
const dialogShow = ref<boolean>(false);
const isLoadingSdses = ref<boolean>(false);
const PdfToWorkWith = ref<PdfItem>({
  id: 0,
  uuid: '',
  name: '',
  remainingDate: '',
  // @ts-ignore
  data: {},
});
const crossCheckComments = ref<any[]>([]);

const resetPagenation = (): void => {
  page.value = 1;
};

const resetSearchForm = (): void => {
  keywordList.value.splice(0);
};

const fetchSdses = async (): Promise<void> => {
  isLoadingSdses.value = true;

  sdses.value.splice(0);
  const statusIdList = [StatusId.FIRST_CHECK_DONE.value];
  const res = await dispatchGetAdminSdses(store, {
    page: page.value - 1,
    limit: limit.value,
    showDeletedSds: false,
    keywordList: keywordList.value,
    statusIdList: statusIdList,
  });
  if (res) {
    sdses.value.splice(0);
    sdses.value = [
      ...res.data.sdses.map((x) => {
        return {
          uuid: x.uuid,
          id: x.id,
          name: x.name,
          note: x.note,
          company_id: x.company_id,
          status_id: x.status_id,
          updated_by: x.updated_by,
          timestamp: x.timestamp,
          published_at: x.published_at,
          assistant_logs: x.assistant_logs,
          created_at: x.created_at,
          updated_at: x.updated_at,
          deleted_at: x.deleted_at,
        };
      }),
    ];
    total.value = res.data.total;
  }

  isLoadingSdses.value = false;
};

const fetchSdsCrossCheckComments = async (sdsUuid: string): Promise<void> => {
  isLoadingSdses.value = true;

  crossCheckComments.value = [];
  const res = await dispatchAdminGetSdsCrossCheckComments(store, {
    sdsUuid: sdsUuid,
  });
  if (res) {
    crossCheckComments.value = res.data;
  }
  isLoadingSdses.value = false;
};

const resetCrossCheckComments = (): void => {
  crossCheckComments.value = [];
};

const downloadSds = async (
  sdsId: string,
  companyId: string,
  fileName: string
): Promise<void> => {
  const res = await dispatchAdminGetSdsPdf(store, {
    companyId: companyId,
    fileUuid: sdsId,
  });
  if (res) {
    let element = document.createElement('a');
    // @ts-ignore
    element.href = `data:application/pdf;base64,${res.data.data}`;
    element.download = fileName;
    element.target = '_blank';
    element.click();
  }
};

const updateSds = async (sdsId: string): Promise<void> => {
  isLoadingSdses.value = true;

  await dispatchUpdateAdminSdsCrossCheckingStart(store, {
    sdsId: sdsId,
  });

  isLoadingSdses.value = false;

  await fetchSdses();
};

const startOfWork = (
  id: number,
  uuid: string,
  name: string,
  remainingDate: string,
  data: Sds
): void => {
  dialogShow.value = true;
  PdfToWorkWith.value = {
    id: id,
    uuid: uuid,
    name: name,
    remainingDate: remainingDate,
    data: data,
  };
};

onMounted(async (): Promise<void> => {
  await fetchSdses();
});
</script>
