<template>
  <div class="d-flex flex-column pt-5 col-12">
    <div class="d-flex flex-column pt-5 col-12">
      <div class="d-flex flex-row align-center">
        <div>
          <v-select
            dense
            outlined
            :items="companyListWithAll"
            v-model="selectedCompanyId"
            @change="fetchDynamicLists"
          ></v-select>
        </div>
        <v-spacer></v-spacer>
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
              動的リストを追加する
            </v-card-title>
            <v-card-text>
              <p class="mb-0">企業名</p>
              <v-combobox
                v-model="companyNames"
                :items="companyList"
                item-text="text"
                item-value="value"
                :rules="[requiredSelection]"
                name="company_id"
                multiple
                outlined
                dense
              />
              <p class="mb-0">動的リスト名</p>
              <v-text-field
                v-model="newDynamicList.name"
                :rules="[required]"
                name="name"
                type="text"
                outlined
                dense
              />
              <p class="mb-0">説明</p>
              <v-textarea
                v-model="newDynamicList.description"
                :rules="[required]"
                name="description"
                type="text"
                outlined
                dense
              />
              <p class="mb-0">クエリ</p>
              <v-textarea
                v-model="newDynamicList.query"
                :rules="[required, sqlSelect]"
                name="query"
                type="text"
                outlined
                dense
              />
            </v-card-text>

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
                @click="createDynamicList"
              >
                作成する
              </v-btn>
            </v-card-actions>
          </v-card>
        </v-dialog>
        <div></div>
      </div>
    </div>
    <div class="d-flex flex-column">
      <AdminDynamicListTable
        :dynamicLists="dynamicLists"
        :itemsPerPage.sync="limit"
        :page.sync="page"
        :total="total"
        @fetchDynamicLists="fetchDynamicLists"
        @getDynamicList="openDynamicListEditDialog"
        @deleteDynamicList="deleteDynamicList"
      />
    </div>
  </div>
</template>

<script setup lang="ts">
import { onMounted, ref, computed } from 'vue';
import { store } from '@/store/index';
import { required, requiredSelection, sqlSelect } from '@/lib/rule';

import AdminDynamicListTable, {
  dynamicList,
} from '@/views/components/views/dashboard/AdminDynamicListTable.vue';

import {
  dispatchAdminCreateDynamicList,
  dispatchAdminUpdateDynamicList,
  dispatchAdminDeleteDynamicList,
  dispatchAdminGetDynamicLists,
} from '@/store/main/actionsAdmin';
import { useCompanyComposable } from '@/views/composables/main/admin/useCompany';

const { companyList, getCompanies } = useCompanyComposable();

const dynamicLists = ref<dynamicList[]>([]);
const total = ref(0);
const page = ref(1);
const limit = ref(50);

const company_id = ref('');
const selectedCompanyId = ref('');

const dialog = ref(false);
const editDynamicListDialog = ref(false);
const companyNames = ref<string[]>([]);
const newDynamicList = ref<dynamicList>({
  id: 0,
  name: '',
  description: '',
  query: '',
  company: {
    name: '',
  },
  company_id: '',
});

const editDynamicList = ref<dynamicList>({
  id: 0,
  name: '',
  description: '',
  query: '',
  company: {
    name: '',
  },
  company_id: '',
});
const isValidForm = computed<boolean>(() => {
  return (
    companyNames.value.name !== [] &&
    newDynamicList.value.description !== '' &&
    newDynamicList.value.query !== ''
  );
});
const isValidEditForm = computed<boolean>(() => {
  return (
    editDynamicList.value.name !== [] &&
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

const enhanceQuery = (query, companyId) => {
  const filter = `sds.company_id = '${companyId}'`;

  query = query.trim().endsWith(';') ? query.trim().slice(0, -1) : query.trim();

  const fromSdsIndex = query.toLowerCase().indexOf('from sds');
  if (fromSdsIndex === -1) {
    return query + ';';
  }

  const afterFromSds = query.slice(fromSdsIndex);
  const whereIndex = afterFromSds.toLowerCase().indexOf(' where ');
  if (whereIndex !== -1) {
    return (
      query.slice(0, fromSdsIndex + whereIndex) +
      ` where ${filter} and` +
      afterFromSds.slice(whereIndex + 7) +
      ';'
    );
  } else {
    return query + ` where ${filter};`;
  }
};

const createDynamicList = async () => {
  for (const company of companyNames.value) {
    const payload = {
      name: newDynamicList.value.name,
      description: newDynamicList.value.description,
      query: enhanceQuery(newDynamicList.value.query, company.value),
      company_id: company.value,
      created_by: store.state.main.userProfile.uuid,
    };
    await dispatchAdminCreateDynamicList(store, payload);
    await fetchDynamicLists();
  }
  dialog.value = false;
};
const updateDynamicList = async () => {
  await fetchDynamicLists();
};
const bindDynamicList = async () => {
  await fetchDynamicLists();
};
const fetchDynamicLists = async () => {
  dynamicLists.value.splice(0);

  const res = await dispatchAdminGetDynamicLists(store, {
    page: page.value - 1,
    limit: limit.value,
    companyId: selectedCompanyId.value,
  });
  if (res && res.data) {
    total.value = res.data.total;
    dynamicLists.value = [
      ...res.data.items.map((item: dynamicList) => {
        return {
          ...item,
          companyName: item.company.name,
          dialog: false,
        };
      }),
    ];
  }
};
const deleteDynamicList = async (dynamicListId: number) => {
  const payload = {
    id: dynamicListId,
  };
  await dispatchAdminDeleteDynamicList(store, payload);
  await fetchDynamicLists();
};

const companyListWithAll = computed<any>(() => {
  return [
    {
      text: '全て',
      value: '',
    },
    ...companyList.value,
  ];
});

onMounted(async (): Promise<void> => {
  await fetchDynamicLists();
  await getCompanies();
});
</script>
