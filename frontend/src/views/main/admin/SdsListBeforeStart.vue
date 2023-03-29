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

        <v-btn
          class="ml-5 custom-form-item"
          outlined
          @click="resetSearchForm(), resetPagenation(), fetchSdses()"
        >
          リセット
        </v-btn>

        <v-btn
          class="ml-5 custom-form-item"
          outlined
          @click="resetPagenation(), fetchSdses()"
        >
          検索する
        </v-btn>
        <SdsSearchForm
          :keywordList.sync="keywordList"
          @change="resetPagenation(), fetchSdses()"
        />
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
          <AdminCompanySdsTableBeforeStart
            class="mt-2"
            :itemsPerPage.sync="limit"
            :page.sync="page"
            :total="total"
            :isLoading="isLoadingSdses"
            @fetchItems="fetchSdses"
            :safetyDataSheets="sdses"
            @startOfWork="startOfWork"
            @showPdf="showPdf"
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
                  >作業を開始してもよろしいですか？</v-card-title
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
                  <p class="mt-5">
                    言語やコピペ可/不可の自動仕分けが正しいか必ず確認してください。<br />
                    自動仕分けが間違っている場合は、再仕分け依頼ボタンを押してください。<br />
                    再仕分け依頼をする場合は、必ずコメントを入力してください。
                  </p>
                  <v-form v-model="isValidForm" ref="form">
                    <v-textarea
                      v-model="PdfToWorkWith.comment"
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
                    color="red darken-1"
                    text
                    :disabled="!isValidForm"
                    @click="
                      dialogShow = false;
                      updateCompanyFileToAssort(PdfToWorkWith.uuid);
                    "
                  >
                    再仕分けを依頼する
                  </v-btn>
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
                    @click="
                      dialogShow = false;
                      updateCompanyFile(PdfToWorkWith.uuid);
                    "
                  >
                    入力作業を開始する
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
import { LanguageId, StatusId } from '@/lib/enum';
import { pdfDisplayOptions } from '@/lib/formItem';
import { required } from '@/lib/rule';
import { store } from '@/store/index';
import {
  dispatchAdminCreateAssistantLogsAssort,
  dispatchAdminGetCompanySdsData,
  dispatchAdminUpdateCompanySdsStatusId,
  dispatchGetAdminSdses,
  dispatchUpdateAdminSdsWorkingStart,
} from '@/store/main/actionsAdmin';
import AdminCompanySdsTableBeforeStart, {
  Sds,
} from '@/views/components/views/dashboard/AdminCompanySdsTableBeforeStart.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import SdsSearchForm from '@/views/components/views/dashboard/SdsSearchForm.vue';
import { computed, onMounted, ref } from 'vue';

export interface PdfItem {
  id: string | undefined;
  uuid: string | undefined;
  name: string | undefined;
  remainingDate: string | undefined;
  data: Sds | undefined;
  comment: string | undefined;
}

const isValidForm = ref<boolean>(false);
const rules = { required: required };

const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const sdses = ref<Sds[]>([]);
const keywordList = ref<Array<string>>([]);
const isLoadingSdses = ref<boolean>(false);

const dialogShow = ref<boolean>(false);

const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref<string>('');
const pdfName = ref<string>('');

const resetPagenation = (): void => {
  page.value = 1;
};

const resetSearchForm = (): void => {
  keywordList.value.splice(0);
};

const fetchSdses = async (): Promise<void> => {
  isLoadingSdses.value = true;

  sdses.value.splice(0);
  const statusIdList = [StatusId.ANALIZED.value];
  const res = await dispatchGetAdminSdses(store, {
    page: page.value - 1,
    limit: limit.value,
    showDeletedSds: false,
    keywordList: keywordList.value,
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
  id: undefined,
  uuid: undefined,
  name: undefined,
  remainingDate: undefined,
  data: undefined,
  comment: undefined,
});

const updateCompanyFileToAssort = async (sdsId: string): Promise<void> => {
  isLoadingSdses.value = true;
  const message = '再仕分けを依頼しました';
  const payload = {
    fileUuid: sdsId,
    statusId: StatusId.ASSORT.value,
    message: message,
  };
  const res = await dispatchAdminUpdateCompanySdsStatusId(store, payload);

  if (res.status === 200) {
    const logsPayload = {
      userId: store.state.main.userProfile.uuid,
      sdsId: sdsId,
      comment: PdfToWorkWith.value.comment,
    };
    const logsResponse = await dispatchAdminCreateAssistantLogsAssort(
      store,
      logsPayload
    );
  }

  isLoadingSdses.value = false;

  await fetchSdses();
};

const updateCompanyFile = async (sdsId: string): Promise<void> => {
  isLoadingSdses.value = true;

  await dispatchUpdateAdminSdsWorkingStart(store, {
    sdsId: sdsId,
  });

  isLoadingSdses.value = false;

  await fetchSdses();
};

const startOfWork = (
  id?: number,
  uuid?: string,
  name?: string,
  remainingDate?: string,
  data?: Sds
): void => {
  dialogShow.value = true;
  PdfToWorkWith.value = {
    id: id,
    uuid: uuid,
    name: name,
    remainingDate: remainingDate,
    data: data,
    comment: undefined,
  };
};

const showPdf = async (item): Promise<void> => {
  await fetchPdfData(item.uuid, item.company_id);
  selectedPdfDisplayOption.value = 'max';
  pdfName.value = item.name;
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
});

const fetchPdfData = async (
  fileUuid: string,
  companyId: string
): Promise<void> => {
  const res = await dispatchAdminGetCompanySdsData(store, {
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
