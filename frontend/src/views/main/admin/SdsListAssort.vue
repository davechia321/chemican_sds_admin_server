<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row-reverse">
        <div
          v-if="selectedPdfDisplayOption != 'none'"
          class="d-flex flex-row pdf-display-selector"
        >
          <v-subheader class="text-no-wrap">PDFの表示</v-subheader>
          <v-select
            class="custom-form-item overflow-visible"
            :items="pdfDisplayOptions"
            item-text="name"
            item-value="value"
            v-model="selectedPdfDisplayOption"
            hide-details
            dense
            outlined
          >
          </v-select>
        </div>
      </div>

      <div class="d-flex flex-row fill-height">
        <div
          class="sds-list-table mr-2"
          v-bind:class="{
            'col-12': selectedPdfDisplayOption === 'none',
            'col-6': selectedPdfDisplayOption === 'default',
            'col-8': selectedPdfDisplayOption === 'min',
            'col-5': selectedPdfDisplayOption === 'max',
          }"
        >
          <AdminCompanySdsTableAssort
            class="mt-2"
            :itemsPerPage.sync="limit"
            :page.sync="page"
            :total="total"
            :isLoading="isLoadingSdses"
            @fetchItems="fetchSdses"
            :safetyDataSheets="sdses"
            @assort="assort"
            @showPdf="showPdf"
            @fetchSdsAssortLogs="fetchSdsAssortLogs"
            :pdfName="pdfName"
          />
        </div>
        <v-card
          class="mt-4 ml-2"
          v-bind:class="{
            'd-none': selectedPdfDisplayOption === 'none',
            'col-6': selectedPdfDisplayOption === 'default',
            'col-4': selectedPdfDisplayOption === 'min',
            'col-7': selectedPdfDisplayOption === 'max',
          }"
        >
          <h6 class="text-h6 primary--text">{{ omitString(pdfName, 40) }} を表示中</h6>
          <PdfViewer
            class="sds-pdf-container"
            v-if="selectedPdfDisplayOption != 'none'"
            :pdf="pdfBlob"
            :fileName="pdfName"
            :pdpageScalefApp="pdpageScalefApp"
          />
        </v-card>
      </div>
      <div class="col">
        <template>
          <v-row justify="center">
            <v-dialog v-model="dialogShow" persistent max-width="820">
              <v-card>
                <v-card-title class="text-h5"
                  >PDFの内容の再仕分けを行います</v-card-title
                >
                <v-card-text>
                  <v-simple-table>
                    <template v-slot:default>
                      <thead>
                        <tr>
                          <th class="text-left">ID</th>
                          <th class="text-left">PDF名</th>
                          <th class="text-left">言語</th>
                          <th class="text-left">コピペ</th>
                          <th class="text-left">単価</th>
                          <th class="text-left">作業締切（残日数）</th>
                        </tr>
                      </thead>
                      <tbody>
                        <tr v-if="PdfToWorkWith">
                          <td>{{ PdfToWorkWith.id }}</td>
                          <td>{{ PdfToWorkWith.name }}</td>
                          <td>
                            {{
                              LanguageId.fromLanguageId(
                                PdfToWorkWith.data.language_id
                              ).text
                            }}
                          </td>
                          <td>
                            {{ PdfToWorkWith.data.is_embedded ? '可' : '不可' }}
                          </td>
                          <td>{{ PdfToWorkWith.data.fee }}円</td>
                          <td>{{ PdfToWorkWith.remainingDate }}</td>
                        </tr>
                      </tbody>
                    </template>
                  </v-simple-table>
                  <p class="mt-5">言語</p>
                  <v-radio-group
                    :rules="[rules.required]"
                    row
                    v-model="assortItem.language_id"
                  >
                    <v-radio
                      v-for="item in LanguageId.values()"
                      :label="item.text"
                      :value="item.value"
                    ></v-radio>
                  </v-radio-group>
                  <p>コピペ</p>
                  <v-radio-group
                    :rules="[rules.selectBool]"
                    row
                    v-model="assortItem.is_embedded"
                  >
                    <v-radio label="可" :value="true"></v-radio>
                    <v-radio label="不可" :value="false"></v-radio>
                  </v-radio-group>
                  <p class="mt-5">
                    分析不可PDFとして顧客へ通知する場合は、必ずコメントを入力してください。
                  </p>
                  <v-form v-model="isValidCannotAnalysis" ref="form">
                    <v-textarea
                      v-model="assortItem.comment"
                      label="お客様企業にお伝えするメッセージを記入してください"
                      rows="2"
                      variant="outlined"
                      placeholder="中国語のようですので分析不可とさせていただきました"
                      :rules="[rules.required]"
                    ></v-textarea>
                  </v-form>
                </v-card-text>
                <v-card-actions>
                  <v-spacer></v-spacer>
                  <v-btn
                    color="red darken-1"
                    text
                    :disabled="!isValidCannotAnalysis"
                    @click="
                      dialogShow = false;
                      cannotAnalysisDialogShow = true;
                    "
                  >
                    分析不可PDFとして顧客へ通知する
                  </v-btn>
                  <v-btn
                    color="green darken-1"
                    text
                    @click="
                      dialogShow = false;
                      resetAssortLogs();
                    "
                  >
                    キャンセル
                  </v-btn>
                  <v-btn
                    color="green darken-1"
                    text
                    :disabled="!isValidAssort"
                    @click="
                      dialogShow = false;
                      resetAssortLogs();
                      updateSdsToBeforeStart(assortItem.sds_id);
                    "
                  >
                    再仕分け結果を確定する
                  </v-btn>
                  <v-btn
                    color="green darken-1"
                    text
                    :disabled="!isValidAssort"
                    @click="
                      dialogShow = false;
                      resetAssortLogs();
                      updateSdsAndStartChecking();
                    "
                  >
                    入力作業を開始する
                  </v-btn>
                </v-card-actions>
                <v-card-text
                  ><p class="font-weight-bold">過去のコメント</p>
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
              </v-card>
            </v-dialog>
            <v-dialog
              v-model="cannotAnalysisDialogShow"
              persistent
              max-width="820"
            >
              <v-card>
                <v-card-title class="text-h5"
                  >本当に分析不可PDFとして顧客へ通知してもよいですか？</v-card-title
                >
                <v-card-text>
                  <p class="font-weight-bold mt-5">顧客に通知されるコメント</p>
                  <p v-html="formatToHtml(assortItem.comment)">
                  </p>
                </v-card-text>
                <v-card-actions>
                  <v-spacer></v-spacer>
                  <v-btn
                    color="red darken-1"
                    text
                    :disabled="!isValidCannotAnalysis"
                    @click="
                      dialogShow = false;
                      cannotAnalysisDialogShow = false;
                      resetAssortLogs();
                      updateSdsToCannotAnalysis(
                        assortItem.sds_id,
                        PdfToWorkWith.name,
                        LanguageId.fromLanguageId(
                          PdfToWorkWith.data.language_id
                        ).text,
                        assortItem.fee,
                        PdfToWorkWith.remainingDate
                      );
                    "
                  >
                    通知する
                  </v-btn>
                  <v-btn
                    color="green darken-1"
                    text
                    @click="
                      cannotAnalysisDialogShow = false;
                      resetAssortLogs();
                    "
                  >
                    キャンセル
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
import { SdsType } from '@/interfaces/model/admin/sds_type';
import { NewSdsType } from '@/lib/constructor/model/admin/sds_type';
import { LanguageId, StatusId } from '@/lib/enum';
import { pdfDisplayOptions } from '@/lib/formItem';
import { formatToDate, omitString, formatToHtml } from '@/lib/formatter';
import { required, selectBool } from '@/lib/rule';
import { send } from '@/lib/slack';
import { store } from '@/store/index';
import {
dispatchAdminCreateAssistantLogsCannotAnalysis,
dispatchAdminGetSdsAssortLogs,
dispatchAdminGetSdsPdf,
dispatchAdminUpdateSdsStatusId,
dispatchAdminUpdateSdsType,
dispatchAdminUpdateSdsTypeAndAssistantLogStart,
dispatchGetAdminSdses,
} from '@/store/main/actionsAdmin';
import AdminCompanySdsTableAssort, {
Sds,
} from '@/views/components/views/dashboard/AdminCompanySdsTableAssort.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import { computed, onMounted, ref, watch } from 'vue';

const isValidCannotAnalysis = ref<boolean>(false);
const isValidAssort = computed(() => {
  return (
    assortItem.value.language_id !== undefined &&
    assortItem.value.is_embedded !== undefined
  );
});

const rules = { required: required, selectBool: selectBool };
const assortLogs = ref<any[]>([]);

const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const sdses = ref<Sds[]>([]);
const isLoadingSdses = ref<boolean>(false);

const dialogShow = ref<boolean>(false);
const cannotAnalysisDialogShow = ref<boolean>(false);

const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref<string>('');
const pdfName = ref<string>('');
const assortItem = ref<SdsType>({ ...NewSdsType });

const fetchSdsAssortLogs = async (sdsUuid: string): Promise<void> => {
  isLoadingSdses.value = true;

  assortLogs.value = [];
  const res = await dispatchAdminGetSdsAssortLogs(store, {
    sdsUuid: sdsUuid,
  });
  if (res) {
    assortLogs.value = res.data;
  }
  isLoadingSdses.value = false;
};

const resetAssortLogs = (): void => {
  assortLogs.value = [];
};

const fetchSdses = async (): Promise<void> => {
  isLoadingSdses.value = true;

  sdses.value.splice(0);
  const statusIdList = [StatusId.ASSORT.value];
  const res = await dispatchGetAdminSdses(store, {
    page: page.value - 1,
    limit: limit.value,
    showDeletedSds: false,
    keywordList: [],
    statusIdList: statusIdList,
  });
  if (res) {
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
          revised_at: x.revised_at,
          assistant_logs: x.assistant_logs,
          created_at: x.created_at,
          updated_at: x.updated_at,
          deleted_at: x.deleted_at,
          is_embedded: x.sds_type.is_embedded,
          fee: x.sds_type.fee,
          language_id: x.sds_type.language_id,
        };
      }),
    ];
    total.value = res.data.total;
  }

  isLoadingSdses.value = false;
};

const PdfToWorkWith = ref<PdfItem>({
  id: 0,
  uuid: '',
  name: '',
  remainingDate: '',
  // @ts-ignore
  data: {},
});

watch(
  [() => assortItem.value.language_id, () => assortItem.value.is_embedded],
  ([languageId, isEmbedded], [oldLanguageId, oldIsEmbedded]) => {
    let fee = 0;

    if (languageId === LanguageId.JAPANESE.value && isEmbedded === true) {
      fee = 250;
    } else if (
      languageId === LanguageId.JAPANESE.value &&
      isEmbedded === false
    ) {
      fee = 250;
    } else if (languageId === LanguageId.ENGLISH.value && isEmbedded === true) {
      fee = 250;
    } else if (
      languageId === LanguageId.ENGLISH.value &&
      isEmbedded === false
    ) {
      fee = 250;
    } else {
      fee = 0;
    }
    assortItem.value.fee = fee;
  }
);

const assort = (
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
  assortItem.value = {
    id: data.id ? data.id : 0,
    sds_id: data.uuid ? data.uuid : '',
    fee: 0,
    language_id: 0,
    is_embedded: false,
    comment: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  };
};

const updateSdsToCannotAnalysis = async (
  sdsId: string,
  filename: string,
  language: string,
  fee: number,
  deadline: string
): Promise<void> => {
  isLoadingSdses.value = true;
  const message = '分析不可PDFとして顧客に通知しました';
  const payload = {
    fileUuid: sdsId,
    statusId: StatusId.ERROR.value,
    message: message,
  };
  const res = await dispatchAdminUpdateSdsStatusId(store, payload);

  if (res.status === 200) {
    const logsPayload = {
      userId: store.state.main.userProfile.uuid,
      sdsId: sdsId,
      comment: assortItem.value.comment,
    };
    const logsResponse = await dispatchAdminCreateAssistantLogsCannotAnalysis(
      store,
      logsPayload
    );
  }

  send(process.env.VUE_APP_SLACK_WEBHOOK_URL_SDS, {
    blocks: [
      {
        type: 'section',
        text: {
          type: 'mrkdwn',
          text: '*以下のPDFを分析不可PDFとして仕分ました*',
        },
      },
      {
        type: 'section',
        text: {
          type: 'mrkdwn',
          text: `ファイル名: ${filename}\n言語: ${language}\n単価: ${fee}\n作業締切日: ${deadline}`,
        },
      },
    ],
  });

  isLoadingSdses.value = false;

  await fetchSdses();
};

const updateSdsToBeforeStart = async (sdsId: string): Promise<void> => {
  isLoadingSdses.value = true;

  await dispatchAdminUpdateSdsType(store, assortItem.value);
  await fetchSdses();

  isLoadingSdses.value = false;
};

const updateSdsAndStartChecking = async (): Promise<void> => {
  isLoadingSdses.value = true;

  await dispatchAdminUpdateSdsTypeAndAssistantLogStart(store, assortItem.value);
  await fetchSdses();

  isLoadingSdses.value = false;
};

const showPdf = async (item): Promise<void> => {
  await fetchPdfData(item.uuid, item.company_id);
  selectedPdfDisplayOption.value = 'max';
  pdfName.value = item.name;
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
});

const fetchPdfData = async (fileUuid: string, companyId): Promise<void> => {
  const res = await dispatchAdminGetSdsPdf(store, {
    companyId: companyId,
    fileUuid: fileUuid,
  });
  if (res) {
    pdfBlob.value = `data:application/pdf;base64,${res.data.data}`;
  }
};

onMounted(async (): Promise<void> => {
  await fetchSdses();
});
</script>
