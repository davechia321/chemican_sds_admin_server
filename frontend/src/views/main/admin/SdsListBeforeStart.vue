<template>
  <v-main class="d-flex flex-row fill-height">
    <div
      class="d-flex flex-column pt-5 col-12 sds-detail-attach wrap-container"
    >
      <div class="d-flex flex-row fill-height">
        <div class="col sds-list-table">
          <CompanySdsTable
            class="mt-2"
            :pageLength="1"
            :page="1"
            :safetyDataSheets="companyFiles"
            @startOfWork="startOfWork"
            @downloadSds="downloadSds"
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
import { StatusId } from '@/lib/enum';
import { store } from '@/store/index';
import {
  dispatchAdminGetCompanySdsData,
  dispatchAdminGetCompanySdses,
  dispatchAdminUpdateCompanySds,
} from '@/store/main/actions';
import CompanySdsTable, {
  CompanySds,
} from '@/views/components/views/dashboard/AdminCompanyFileTableBeforeStart.vue';
import { onMounted, ref } from 'vue';

export interface PdfItem {
  id: string | undefined;
  uuid: string | undefined;
  name: string | undefined;
  remainingDate: string | undefined;
  data: CompanySds | undefined;
}

const companyFiles = ref<CompanySds[]>([]);

const dialogShow = ref<boolean>(false);

const fetchCompanySdses = async (): Promise<void> => {
  companyFiles.value.splice(0);
  const statusIdList = [StatusId.ANALIZED.value];
  const res = await dispatchAdminGetCompanySdses(store, {
    statusIdList: statusIdList,
  });
  if (res) {
    companyFiles.value = res.data.sdses;
  }
};

const PdfToWorkWith = ref<PdfItem>();

const updateCompanyFile = async (
  fileId: string,
  data: CompanySds
): Promise<void> => {
  const res = await dispatchAdminUpdateCompanySds(store, {
    fileId: fileId,
    form: {
      country: data.country,
      name: data.name,
      note: data.note,
      status_id: StatusId.ANALIZED.value,
      published_at: data.published_at,
    },
  });
  if (res) {
    await fetchCompanySdses();
  }
};

const startOfWork = (
  id?: number,
  uuid?: string,
  name?: string,
  remainingDate?: string,
  data?: CompanySds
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

onMounted(async (): Promise<void> => {
  await fetchCompanySdses();
});
</script>
