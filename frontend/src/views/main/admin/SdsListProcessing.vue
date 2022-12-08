<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <CompanyFileTable
            class="mt-2"
            :pageLength="1"
            :page="1"
            :safetyDataSheets="companyFiles"
            pageType="processing"
            @startOfWork="startOfWork"
          />
        </div>
      </div>
      <div class="col">
        <template>
          <v-row justify="center">
            <v-dialog v-model="dialogShow" persistent max-width="560">
              <v-card>
                <v-card-title class="text-h5"
                  >作業を開始してもよろしいですか？</v-card-title
                >
                <v-card-text>
                  <v-simple-table>
                    <template v-slot:default>
                      <thead>
                        <tr>
                          <th class="text-left"> ID </th>
                          <th class="text-left"> PDF名 </th>
                          <th class="text-left"> 作業締切（残日数） </th>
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
                    @click="dialogShow = false"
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
import { onMounted, ref } from 'vue';

import { store } from '@/store/index';
import {
  dispatchGetCompanyFilesCount,
  dispatchUpdateCompanyFile,
} from '@/store/main/actions';
import { readCompany } from '@/store/main/getters';
import { commitSetCompany } from '@/store/main/mutations';
import CompanyFileTable, {
  CompanyFile,
} from '@/views/components/views/dashboard/AdminCompanyFileTable.vue';

export interface PdfItem {
  id: string | undefined;
  name: string | undefined;
  remainingDate: string | undefined;
}

const companyFiles = ref<CompanyFile[]>([]);

const currentIndex = ref(0);
const dialogShow = ref<boolean>(false);

const fetchCompanyFiles = async (): Promise<void> => {
  //companyFiles.value.splice(0);

  /* const res = await dispatchGetCompanyFiles(store, {
    companyId: store.state.main.company.uuid,
  });
  if (res) {
    companyFiles.value.push(
      ...res.data.files.map((x) => {
        return { ...x, check: false };
      })
    );
  } */
  companyFiles.value = [
    {
      id: '00001',
      uuid: '5bcee672-8a7b-4c69-8929-7d7653adfa59',
      country: null,
      name: 'ethanol.pdf',
      note: 'メモ',
      company_id: '9b0186d2-26fc-4dc8-833d-14904d31610e',
      status_id: 10000,
      user_id: '09c94b5b-feb4-430f-b1e5-aa18c7587e17',
      user_name: '松崎洋介',
      check: false,
      timestamp: 1560000000,
      published_at: '2022-12-04T06:40:48.580289',
      created_at: '2022-12-04T06:40:48.580289',
      updated_at: '2022-12-04T06:40:48.580289',
      deleted_at: null,
    },
    {
      id: '00002',
      uuid: '5bcee672-8a7b-4c69-8929-7d7653adfa59',
      country: null,
      name: 'ethanol.pdf',
      note: 'メモ',
      company_id: '9b0186d2-26fc-4dc8-833d-14904d31610e',
      status_id: 10000,
      user_id: '09c94b4b-feb4-430f-b1e5-aa18c7587e17',
      user_name: '松崎洋介',
      check: false,
      timestamp: 1560000000,
      published_at: '2022-12-08T06:40:48.580289',
      created_at: '2022-12-08T06:40:48.580289',
      updated_at: '2022-12-08T06:40:48.580289',
      deleted_at: null,
    },
    {
      id: '00003',
      uuid: '5bcee672-8a7b-4c69-8929-7d8653adfa59',
      country: null,
      name: 'ethanol.pdf',
      note: 'メモ',
      company_id: '9b0186d2-26fc-4dc8-833d-14904d31610e',
      status_id: 0,
      user_id: '09c94b4b-feb4-430f-b1e5-aa18c7587e17',
      user_name: '',
      check: false,
      timestamp: 1560000000,
      published_at: '2022-12-03T06:40:48.580289',
      created_at: '2022-12-03T06:40:48.580289',
      updated_at: '2022-12-03T06:40:48.580289',
      deleted_at: null,
    },
  ];
};

const fetchCompanyFilesCount = async (): Promise<void> => {
  const res = await dispatchGetCompanyFilesCount(store, {
    companyId: store.state.main.company.uuid,
  });
  if (res) {
    commitSetCompany(store, {
      ...readCompany(store),
      uploaded_file_number: res.data.total,
    });
  }
};

const updateCompanyFile = async (
  fileId: string,
  data: CompanyFile
): Promise<void> => {
  const res = await dispatchUpdateCompanyFile(store, {
    companyId: store.state.main.company.uuid,
    fileId: fileId,
    form: {
      country: data.country,
      name: data.name,
      note: data.note,
      status_id: data.status_id,
      company_name: data.sds.company_name,
      product_name: data.sds.product_name,
      data: JSON.stringify(data.sds.data),
      whole_text: data.sds.whole_text,
      published_at: data.published_at,
    },
  });
  if (res) {
    await fetchCompanyFiles();
    await fetchCompanyFilesCount();
  }
};

const PdfToWorkWith = ref<PdfItem>();

const startOfWork = (
  id?: string,
  name?: string,
  remainingDate?: string
): void => {
  dialogShow.value = true;
  PdfToWorkWith.value = {
    id: id,
    name: name,
    remainingDate: remainingDate,
  };
  console.log(PdfToWorkWith);
};

onMounted(async (): Promise<void> => {
  await fetchCompanyFiles();
  await fetchCompanyFilesCount();
});
</script>
