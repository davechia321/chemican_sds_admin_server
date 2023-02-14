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
                  <v-radio-group row>
                    <v-radio
                      v-for="item in LanguageId.values()"
                      :label="item.text"
                      :value="item.value"
                    ></v-radio>
                  </v-radio-group>
                  <p>コピペ</p>
                  <v-radio-group row>
                    <v-radio label="可" :value="true"></v-radio>
                    <v-radio label="不可" :value="false"></v-radio>
                  </v-radio-group>
                </v-card-text>
                <v-card-actions>
                  <v-spacer></v-spacer>
                  <v-btn color="red darken-1" text @click="dialogShow = false">
                    分析不可PDFとして顧客へ通知する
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
                    OK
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
import { store } from '@/store/index';
import {
  dispatchGetAdminSdses,
  dispatchGetCompanySdsData,
  dispatchUpdateAdminSdsWorkingStart,
} from '@/store/main/actions';
import AdminCompanySdsTableAssort, {
  Sds,
} from '@/views/components/views/dashboard/AdminCompanySdsTableAssort.vue';
import PdfViewer from '@/views/components/views/dashboard/PdfViewer.vue';
import { computed, onMounted, ref } from 'vue';

export interface PdfItem {
  id: string | undefined;
  uuid: string | undefined;
  name: string | undefined;
  remainingDate: string | undefined;
  data: Sds | undefined;
}

const total = ref<number>(0);
const page = ref<number>(1);
const limit = ref<number>(50);
const sdses = ref<Sds[]>([]);
const isLoadingSdses = ref<boolean>(false);

const dialogShow = ref<boolean>(false);

const selectedPdfDisplayOption = ref<string>('none');
const pdfBlob = ref<string>('');
const pdfName = ref<string>('');

const fetchSdses = async (): Promise<void> => {
  isLoadingSdses.value = true;

  sdses.value.splice(0);
  const statusIdList = [StatusId.ANALIZED.value];
  const res = await dispatchGetAdminSdses(store, {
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
          // テスト
          is_embedded: [true, false][Math.floor(Math.random() * 2)],
          fee: [150, 200, 250][Math.floor(Math.random() * 3)],
          language_id: [16, 44, 88][Math.floor(Math.random() * 3)],
        };
      }),
    ];
    total.value = res.data.total;
  }

  isLoadingSdses.value = false;
};

const PdfToWorkWith = ref<PdfItem>();

const updateCompanyFile = async (sdsId: string): Promise<void> => {
  isLoadingSdses.value = true;

  await dispatchUpdateAdminSdsWorkingStart(store, {
    sdsId: sdsId,
  });

  isLoadingSdses.value = false;

  await fetchSdses();
};

const assort = (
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
  };
};

const showPdf = async (item): Promise<void> => {
  await fetchPdfData(item.uuid);
  selectedPdfDisplayOption.value = 'max';
  pdfName.value = item.name;
};

const pdpageScalefApp = computed((): string => {
  return selectedPdfDisplayOption.value == 'max' ? 'page-width' : 'page-fit';
});

const fetchPdfData = async (fileUuid: string): Promise<void> => {
  const res = await dispatchGetCompanySdsData(store, {
    companyId: store.state.main.company.uuid,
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
