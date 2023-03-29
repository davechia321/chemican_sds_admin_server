<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <AdminCompanySdsTableProcessing
            class="mt-2"
            :itemsPerPage.sync="limit"
            :page.sync="page"
            :total="total"
            :safetyDataSheets="assistantLogs"
            :isLoading="isLoadingSdses"
            @fetchItems="fetchSdses"
            @downloadSds="downloadSds"
            @skip="skip"
          />
        </div>
      </div>
      <div class="col">
        <template>
          <v-row justify="center">
            <v-dialog v-model="dialogShow" persistent max-width="520">
              <v-card>
                <v-card-title class="text-h5"
                  >本当にスキップしてもよろしいですか？</v-card-title
                >
                <v-card-text>
                  <p class="mt-5">
                    スキップをする場合は、必ずコメントを入力してください。
                  </p>
                  <v-form v-model="isValidForm" ref="form">
                    <v-textarea
                      v-model="skipPdf.comment"
                      label="コメント"
                      rows="2"
                      variant="outlined"
                      :rules="[rules.required]"
                    ></v-textarea>
                  </v-form>
                </v-card-text>
                <v-card-actions>
                  <v-spacer></v-spacer>
                  <v-btn
                    color="green darken-1"
                    text
                    @click="dialogShow = false"
                  >
                    キャンセル
                  </v-btn>
                  <v-btn
                    color="green darken-1"
                    text
                    :disabled="!isValidForm"
                    @click="
                      dialogShow = false;
                      updateCompanyFileToAssort(
                        skipPdf.uuid,
                        skipPdf.assistantLogId
                      );
                    "
                  >
                    スキップする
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
import { StatusId } from '@/lib/enum';
import { required } from '@/lib/rule';
import { store } from '@/store/index';
import {
  dispatchAdminCreateAssistantLogsAssort,
  dispatchAdminDeleteAssistantLogs,
  dispatchAdminGetCompanySdsData,
  dispatchAdminUpdateCompanySdsStatusId,
  dispatchGetAdminAssistantLogsWithSds,
} from '@/store/main/actionsAdmin';
import AdminCompanySdsTableProcessing, {
  AssistantLog,
} from '@/views/components/views/dashboard/AdminCompanySdsTableProcessing.vue';
import { onMounted, ref } from 'vue';

export interface PdfItem {
  uuid: string | undefined;
  assistantLogId: number | undefined;
  comment: string | undefined;
}

const isValidForm = ref<boolean>(false);
const rules = { required: required };

const assistantLogs = ref<AssistantLog[]>([]);
const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const isLoadingSdses = ref<boolean>(false);
const dialogShow = ref<boolean>(false);
const skipPdf = ref<PdfItem>({
  uuid: undefined,
  assistantLogId: undefined,
  comment: undefined,
});

const fetchSdses = async (): Promise<void> => {
  isLoadingSdses.value = true;

  assistantLogs.value.splice(0);
  const statusIdList = [StatusId.ASSISTANT_CHECKING.value];
  const res = await dispatchGetAdminAssistantLogsWithSds(store, {
    userId: store.state.main.userProfile.uuid,
    page: page.value - 1,
    limit: limit.value,
    showDeletedSds: false,
    statusIdList: statusIdList,
  });
  if (res) {
    total.value = res.data.total;
    assistantLogs.value = [
      ...res.data.assistant_logs.map((x) => {
        return {
          id: x.id,
          file_id: x.file_id,
          user_id: x.user_id,
          started_at: x.started_at,
          ended_at: x.ended_at,
          created_at: x.created_at,
          updated_at: x.updated_at,
          deleted_at: x.deleted_at,
          user: x.user,
          sds: x.sds,
        };
      }),
    ];
  }

  isLoadingSdses.value = false;
};

const updateCompanyFileToAssort = async (
  sdsId: string,
  assistantLogId: number
): Promise<void> => {
  isLoadingSdses.value = true;

  // assistant logを削除
  const deletePayload = {
    assistantLogId: assistantLogId,
  };
  const deleteResponse = await dispatchAdminDeleteAssistantLogs(
    store,
    deletePayload
  );

  if (deleteResponse.status === 200) {
    const message =
      'スキップを完了しました。スキップしたSDSは「再仕分けSDS」に移動しました。';
    const updatePayload = {
      fileUuid: sdsId,
      statusId: StatusId.ASSORT.value,
      message: message,
    };
    const updateResponse = await dispatchAdminUpdateCompanySdsStatusId(
      store,
      updatePayload
    );
  }

  if (deleteResponse.status === 200) {
    const logsPayload = {
      userId: store.state.main.userProfile.uuid,
      sdsId: sdsId,
      comment: skipPdf.value.comment,
    };
    const logsResponse = await dispatchAdminCreateAssistantLogsAssort(
      store,
      logsPayload
    );
  }

  isLoadingSdses.value = false;

  await fetchSdses();
};

const downloadSds = async (
  sdsId: string,
  companyId: string,
  fileName: string
): Promise<void> => {
  const res = await dispatchAdminGetCompanySdsData(store, {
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

const skip = (uuid?: string, assistantLogId?: number): void => {
  dialogShow.value = true;
  skipPdf.value = {
    uuid: uuid,
    assistantLogId: assistantLogId,
    comment: undefined,
  };
};

onMounted(async (): Promise<void> => {
  await fetchSdses();
});
</script>
