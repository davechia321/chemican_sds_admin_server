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
                    @click="
                      dialogShow = false;
                      updateCompanyFile(PdfToWorkWith.uuid, PdfToWorkWith.data);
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
import { AdminStatusId } from '@/lib/enum';
import { store } from '@/store/index';
import {
  dispatchAdminGetCompanyFiles,
  dispatchAdminUpdateCompanyFile,
} from '@/store/main/actions';
import CompanyFileTable, {
  CompanyFile,
} from '@/views/components/views/dashboard/AdminCompanyFileTable.vue';
import { onMounted, ref } from 'vue';

export interface PdfItem {
  id: string | undefined;
  uuid: string | undefined;
  name: string | undefined;
  remainingDate: string | undefined;
  data: CompanyFile | undefined;
}

const companyFiles = ref<CompanyFile[]>([]);

const dialogShow = ref<boolean>(false);

const fetchCompanyFiles = async (): Promise<void> => {
  companyFiles.value.splice(0);
  const statusIdList = [
    AdminStatusId.ANALIZED.value,
    AdminStatusId.ASSISTANT_CHECKING.value,
  ];
  const res = await dispatchAdminGetCompanyFiles(store, {
    statusIdList: statusIdList,
  });
  if (res) {
    companyFiles.value.push(
      ...res.data.files.map((x) => {
        return { ...x };
      })
    );
  }
};

const PdfToWorkWith = ref<PdfItem>();

const updateCompanyFile = async (
  fileId: string,
  data: CompanyFile
): Promise<void> => {
  const res = await dispatchAdminUpdateCompanyFile(store, {
    fileId: fileId,
    form: {
      country: data.country,
      name: data.name,
      note: data.note,
      status_id: AdminStatusId.PROCESSED.value,
      published_at: data.published_at,
    },
  });
  if (res) {
    await fetchCompanyFiles();
  }
};

const startOfWork = (
  id?: string,
  uuid?: string,
  name?: string,
  remainingDate?: string,
  data?: CompanyFile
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
  await fetchCompanyFiles();
});
</script>
