<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="content-item-title col-4">更新日</td>
        <td v-if="!isEditing">
          <div>{{ formatToDate(publishedAt) }}</div>
        </td>
        <td v-else>
          <v-dialog
            ref="dialog"
            v-model="modal"
            persistent
            label="更新日"
            width="290px"
          >
            <template v-slot:activator="{ on, attrs }">
              <v-text-field
                :value="formatToDate(publishedAt)"
                label="更新日"
                prepend-icon="mdi-calendar"
                readonly
                v-bind="attrs"
                v-on="on"
              ></v-text-field>
            </template>
            <v-date-picker
              :value="publishedAt"
              @input="updatePublishedAt"
              locale="ja"
              scrollable
            >
              <v-spacer></v-spacer>
              <v-btn text color="primary" @click="closeDatePicker">OK</v-btn>
            </v-date-picker>
          </v-dialog>
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">ステータス</td>
        <td v-if="!isEditing">
          <div>{{ StatusId.fromStatusId(statusId).text }}</div>
        </td>
        <td v-else>
          <v-select
            :value="statusId"
            @input="updateStatusId"
            :items="statusList"
            label="ステータス"
          />
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">発行企業</td>
        <td v-if="!isEditing">
          <div>{{ companyName }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="companyName"
            @input="updateCompanyName"
            label="発行企業名"
          />
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">製品名</td>
        <td v-if="!isEditing">
          <div>{{ productName }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="productName"
            @input="updateProductName"
            label="製品名"
          />
        </td>
      </tr>
      <tr>
        <td class="content-item-title col-4">備考欄</td>
        <td v-if="!isEditing">
          <div>{{ note }}</div>
        </td>
        <td v-else>
          <v-textarea :value="note" @input="updateNote" label="備考欄" />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { ref } from 'vue';

import { formatToDate } from '@/lib/formatter';
import { statusList } from '@/lib/formItem';
import { StatusId } from '@/lib/enum';

export interface SdsDataDetail {
  text: string;
  section: number;
  page: number;
  bbox: Array<number>;
}

defineProps({
  statusId: {
    type: Number,
    default: null,
  },
  publishedAt: {
    type: String,
    default: null,
  },
  companyName: {
    type: String,
    default: '',
  },
  productName: {
    type: String,
    default: '',
  },
  note: {
    type: String,
    default: '',
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const modal = ref<boolean>(false);

const closeDatePicker = (): void => {
  modal.value = false;
};

const emits = defineEmits<{
  (e: 'update:publishedAt', data: Object): void;
  (e: 'update:companyName', data: Object): void;
  (e: 'update:productName', data: Object): void;
  (e: 'update:statusId', data: Object): void;
  (e: 'update:note', data: Object): void;
}>();

const updatePublishedAt = (e: string) => {
  emits('update:publishedAt', e);
};

const updateCompanyName = (e: string) => {
  emits('update:companyName', e);
};

const updateProductName = (e: string) => {
  emits('update:productName', e);
};

const updateStatusId = (e: string) => {
  emits('update:statusId', e);
};

const updateNote = (e: string) => {
  emits('update:note', e);
};
</script>
