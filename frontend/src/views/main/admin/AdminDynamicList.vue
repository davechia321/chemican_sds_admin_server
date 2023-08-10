<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-row align-center">
      <v-dialog v-model="dialog" width="500" :retain-focus="false">
        <template v-slot:activator="dialogActivator">
          <v-tooltip bottom>
            <template v-slot:activator="tooltipActivator">
              <v-btn
                class="ml-5 custom-form-item"
                outlined
                v-on="{ ...tooltipActivator.on, ...dialogActivator.on }"
                v-bind="{
                  ...tooltipActivator.attrs,
                  ...dialogActivator.attrs,
                }"
              >
                <v-icon left>mdi-plus</v-icon>
                動的リストを追加する
              </v-btn>
            </template>
            <span>動的リストを追加します</span>
          </v-tooltip>
        </template>

        <v-card>
          <v-card-title class="text-h5 lighten-2">
            ユーザーを招待
          </v-card-title>
          <v-card-text> </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="dialog = false">
              キャンセル
            </v-btn>
            <v-btn
              color="primary"
              :disabled="!isValidForm"
              text
              @click="postCreateDynamicList"
            >
              作成する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>

      <v-dialog
        v-model="editDynamicListDialog"
        width="500"
        :retain-focus="false"
      >
        <v-card>
          <v-card-title class="text-h5 lighten-2">
            動的リストを修正
          </v-card-title>
          <v-card-text> </v-card-text>

          <v-divider></v-divider>

          <v-card-actions>
            <v-spacer></v-spacer>
            <v-btn color="cancel" text @click="closeDynamicListEditDialog">
              キャンセル
            </v-btn>
            <v-btn
              color="primary"
              :disabled="!isValidEditForm"
              text
              @click="postUpdateDynamicList"
            >
              更新する
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-dialog>
    </div>
    <div class="d-flex flex-column">
      <AdminDynamicListTable
        :dynamicLists="dynamicLists"
        :itemsPerPage.sync="limit"
        :page.sync="page"
        :total="total"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref, computed } from 'vue';

import AdminDynamicListTable, {
  dynamicList,
} from '@/views/components/views/dashboard/AdminDynamicListTable.vue';

const dynamicLists = ref<dynamicList[]>([]);
const total = ref(0);
const page = ref(1);
const limit = ref(50);

const dialog = ref(false);
const editDynamicListDialog = ref(false);
const newDynamicList = ref<dynamicList>({
  id: 0,
  name: '',
  description: '',
  query: '',
  created_at: '',
  company: {
    name: '',
  },
});
const editDynamicList = ref<dynamicList>({
  id: 0,
  name: '',
  description: '',
  query: '',
  created_at: '',
  company: {
    name: '',
  },
});
const isValidForm = computed<boolean>(() => {
  return (
    newDynamicList.value.name !== '' &&
    newDynamicList.value.description !== '' &&
    newDynamicList.value.query !== ''
  );
});
const isValidEditForm = computed<boolean>(() => {
  return (
    editDynamicList.value.name !== '' &&
    editDynamicList.value.description !== '' &&
    editDynamicList.value.query !== ''
  );
});
const openDynamicListEditDialog = (e: dynamicList) => {
  editDynamicList.value = e;
  editDynamicListDialog.value = true;
};
const closeDynamicListEditDialog = () => {
  editDynamicListDialog.value = false;
};
const createDynamicList = async () => {
  await getDynamicLists();
};
const updateDynamicList = async () => {
  await getDynamicLists();
};
const bindDynamicList = async () => {
  await getDynamicLists();
};
const getDynamicLists = async () => {
  const res = await getDynamicLists({
    page: page.value,
    limit: limit.value,
  });
  dynamicLists.value = res.data;
  total.value = res.total;
};
const deleteDynamicList = async (dynamicListId: number) => {
  await getDynamicLists();
};

onMounted(async (): Promise<void> => {
  //await getDynamicLists();
});
</script>
