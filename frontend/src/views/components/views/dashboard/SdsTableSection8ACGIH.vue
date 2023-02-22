<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">区分</td>
        <td v-if="!isEditing">
          <div>{{ section8ACGIH.category }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8ACGIHCateoryList"
            :value="section8ACGIH.category"
            @change="updateCategory"
            name="category"
            label="区分"
            type="text"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            chips
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">ppm</td>
        <td v-if="!isEditing">
          <div>{{ section8ACGIH.ppm }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8ACGIH.ppm"
            @input="updatePpm"
            :hint="hint"
            name="ppm"
            label="ppm"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2">
          <v-btn fab color="error" x-small @click="deleteData">
            <v-icon> mdi-minus </v-icon>
          </v-btn>
        </td>
        <td class="content-item-title col-4">許容量</td>
        <td v-if="!isEditing">
          <div>{{ section8ACGIH.amount }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8ACGIH.amount"
            @input="updateAmount"
            :hint="hint"
            name="amount"
            label="許容量"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">その他</td>
        <td v-if="!isEditing">
          <div>{{ section8ACGIH.other }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8ACGIH.other"
            @input="updateOther"
            :hint="hint"
            name="other"
            label="その他"
            type="text"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { PropType } from 'vue';
import { section8ACGIHCateoryList } from '@/lib/formItem';
import { FormItem } from '@/interfaces/lib/model';

export interface SdsSection8ACGIH {
  id: number;
  sds_id: string;
  sds_product_id: string;
  category: string;
  ppm: string;
  amount: string;
  other: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  section8ACGIH: {
    type: Object as PropType<SdsSection8ACGIH>,
    required: true,
    default: () => {},
  },
  length: {
    type: Number,
    default: 0,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const hint = '|(半角バーティカルバー)区切りでCSV出力時に複数の値を保持できます';

const emits = defineEmits<{
  (e: 'update:section8ACGIH', data: SdsSection8ACGIH): void;
  (e: 'deleteData'): void;
}>();

const updateCategory = (e: string | FormItem) => {
  const data = { ...props.section8ACGIH };

  if (typeof e == 'string') {
    data.category = e;
  } else if (e?.text) {
    data.category = e.text;
  } else {
    data.category = '';
  }

  emits('update:section8ACGIH', data);
};

const updatePpm = (e: string) => {
  const data = { ...props.section8ACGIH };
  data.ppm = e;

  emits('update:section8ACGIH', data);
};

const updateAmount = (e: string) => {
  const data = { ...props.section8ACGIH };
  data.amount = e;

  emits('update:section8ACGIH', data);
};

const updateOther = (e: string) => {
  const data = { ...props.section8ACGIH };
  data.other = e;

  emits('update:section8ACGIH', data);
};

const deleteData = (): void => {
  emits('deleteData');
};
</script>
