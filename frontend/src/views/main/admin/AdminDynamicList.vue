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
              <p class="mb-0">ハイライト</p>
              <v-treeview
                selectable
                item-disabled="locked"
                :items="highlightItems"
              ></v-treeview>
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
import { StatusId } from '@/lib/enum';

const { companyList, getCompanies } = useCompanyComposable();
const highlightItems = [
  {
    id: 100,
    name: '全て',
    children: [
      {
        id: 0,
        name: '0. 基礎情報',
        children: [
          {
            id: 1,
            name: 'SDSアップロード日',
          },
          {
            id: 2,
            name: '作成日・発行日・制定日',
          },
          {
            id: 3,
            name: '最新の更新日・改訂日',
          },
          {
            id: 4,
            name: 'ステータス',
          },
          {
            id: 5,
            name: '備考欄',
          },
        ],
      },
      {
        id: 6,
        name: '1. 製品情報',
        children: [
          {
            id: 7,
            name: '商品名・製品名・化学物質等の名称',
          },
        ],
      },
      {
        id: 8,
        name: '1. 会社情報',
        children: [
          {
            id: 9,
            name: 'タイプ',
          },
          {
            id: 10,
            name: '名前',
          },
          {
            id: 11,
            name: '住所',
          },
          {
            id: 12,
            name: '電話番号',
          },
          {
            id: 13,
            name: 'メールアドレス',
          },
        ],
      },
      {
        id: 14,
        name: '2. 物理化学的危険性',
        children: [
          {
            id: 15,
            name: '項目',
          },
          {
            id: 16,
            name: '区分',
          },
          {
            id: 17,
            name: '区分（自由入力）',
          },
        ],
      },
      {
        id: 18,
        name: '2. GHSラベル',
        children: [
          {
            id: 19,
            name: '爆弾の爆発',
          },
          {
            id: 20,
            name: '炎',
          },
          {
            id: 21,
            name: '円上の炎',
          },
          {
            id: 22,
            name: 'ガスボンベ',
          },
          {
            id: 23,
            name: '腐食性',
          },
          {
            id: 24,
            name: 'どくろ',
          },
          {
            id: 25,
            name: '感嘆符',
          },
          {
            id: 26,
            name: '健康有害性',
          },
          {
            id: 27,
            name: '環境',
          },
          {
            id: 28,
            name: '注意喚起語',
          },
        ],
      },
      {
        id: 29,
        name: '3. 組織及び製品情報',
        children: [
          {
            id: 30,
            name: '構成',
          },
          {
            id: 31,
            name: '化学物質名',
          },
          {
            id: 32,
            name: 'CAS番号',
          },
          {
            id: 33,
            name: '化審法番号',
          },
          {
            id: 34,
            name: '安衛法番号',
          },
          {
            id: 35,
            name: '含有割合・含有量・濃度',
          },
          {
            id: 36,
            name: '単位',
          },
        ],
      },
      {
        id: 37,
        name: '8. 曝露限界値',
        children: [
          {
            id: 38,
            name: '成分名',
          },
          {
            id: 40,
            name: 'CAS',
          },
          {
            id: 41,
            name: '区分',
          },
          {
            id: 42,
            name: 'ppm',
          },
          {
            id: 43,
            name: 'mg/m3',
          },
          {
            id: 44,
            name: 'その他',
          },
        ],
      },
      {
        id: 45,
        name: '9. 物理的及び化学的性質',
        children: [
          {
            id: 46,
            name: '外観',
          },
          {
            id: 47,
            name: '物理的状態',
          },
          {
            id: 48,
            name: '形状・性状',
          },
          {
            id: 49,
            name: '引火点',
          },
          {
            id: 50,
            name: '計測方法・測定方法・方法',
          },
          {
            id: 51,
            name: '沸点',
          },
          {
            id: 52,
            name: '計測方法・測定方法・方法',
          },
        ],
      },
      {
        id: 53,
        name: '14. 輸送上の注意',
        children: [
          {
            id: 54,
            name: 'UN番号',
          },
        ],
      },
      {
        id: 55,
        name: '15. 適用法令',
        children: [
          {
            id: 56,
            name: '成分名',
          },
          {
            id: 57,
            name: 'CAS',
          },
          {
            id: 57,
            name: '該当する法令',
          },
          {
            id: 58,
            name: '該当しない（非該当）法令',
          },
        ],
      },
    ],
  },
];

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
  const filter = `sds.company_id = '${companyId}' AND (sds.status_id = ${StatusId.SECOND_CHECK_DONE} OR sds.status_id = ${StatusId.PROCESSED} OR sds.status_id = ${StatusId.COMPLETED})`;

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
