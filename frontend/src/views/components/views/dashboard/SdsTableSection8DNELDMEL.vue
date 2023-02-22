<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">使用者</td>
        <td v-if="!isEditing">
          <div>{{ section8DNELDMEL.category_user }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8DNELDMELCateoryUserList"
            :value="section8DNELDMEL.category_user"
            @change="updateCategoryUser"
            name="categoryUser"
            label="使用者"
            type="text"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            chips
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">期間</td>
        <td v-if="!isEditing">
          <div>{{ section8DNELDMEL.category_term }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8DNELDMELCateoryTermList"
            :value="section8DNELDMEL.category_term"
            @change="updateCategoryTerm"
            name="categoryTerm"
            label="期間"
            type="text"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            chips
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">経路</td>
        <td v-if="!isEditing">
          <div>{{ section8DNELDMEL.category_dust_route }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8DNELDMELCateoryDustRouteList"
            :value="section8DNELDMEL.category_dust_route"
            @change="updateCategoryDustRoute"
            name="categoryDustRoute"
            label="経路"
            type="text"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            chips
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2">
          <v-btn fab color="error" x-small @click="deleteData">
            <v-icon> mdi-minus </v-icon>
          </v-btn>
        </td>
        <td class="content-item-title col-4">計測方法</td>
        <td v-if="!isEditing">
          <div>{{ section8DNELDMEL.category_measurement }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8DNELDMELCateoryMeasurementList"
            :value="section8DNELDMEL.category_measurement"
            @change="updateCategoryMeasurement"
            name="categoryMeasurement"
            label="計測方法"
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
          <div>{{ section8DNELDMEL.ppm }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8DNELDMEL.ppm"
            @input="updatePpm"
            :hint="hint"
            name="ppm"
            label="ppm"
            type="text"
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">許容量</td>
        <td v-if="!isEditing">
          <div>{{ section8DNELDMEL.amount }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8DNELDMEL.amount"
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
          <div>{{ section8DNELDMEL.other }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8DNELDMEL.other"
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
import {
  section8DNELDMELCateoryDustRouteList,
  section8DNELDMELCateoryMeasurementList,
  section8DNELDMELCateoryTermList,
  section8DNELDMELCateoryUserList,
} from '@/lib/formItem';
import { FormItem } from '@/interfaces/lib/model';

export interface SdsSection8DNELDMEL {
  id: number;
  sds_id: string;
  sds_product_id: string;
  category_user: string;
  category_term: string;
  category_dust_route: string;
  category_measurement: string;
  ppm: string;
  amount: string;
  other: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  section8DNELDMEL: {
    type: Object as PropType<SdsSection8DNELDMEL>,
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
  (e: 'update:section8DNELDMEL', data: SdsSection8DNELDMEL): void;
  (e: 'deleteData'): void;
}>();

const updateCategoryUser = (e: string | FormItem) => {
  const data = { ...props.section8DNELDMEL };

  if (typeof e == 'string') {
    data.category_user = e;
  } else if (e?.text) {
    data.category_user = e.text;
  } else {
    data.category_user = '';
  }

  emits('update:section8DNELDMEL', data);
};

const updateCategoryTerm = (e: string | FormItem) => {
  const data = { ...props.section8DNELDMEL };

  if (typeof e == 'string') {
    data.category_term = e;
  } else if (e?.text) {
    data.category_term = e.text;
  } else {
    data.category_term = '';
  }

  emits('update:section8DNELDMEL', data);
};

const updateCategoryDustRoute = (e: string | FormItem) => {
  const data = { ...props.section8DNELDMEL };

  if (typeof e == 'string') {
    data.category_dust_route = e;
  } else if (e?.text) {
    data.category_dust_route = e.text;
  } else {
    data.category_dust_route = '';
  }

  emits('update:section8DNELDMEL', data);
};

const updateCategoryMeasurement = (e: string | FormItem) => {
  const data = { ...props.section8DNELDMEL };

  if (typeof e == 'string') {
    data.category_measurement = e;
  } else if (e?.text) {
    data.category_measurement = e.text;
  } else {
    data.category_measurement = '';
  }

  emits('update:section8DNELDMEL', data);
};

const updatePpm = (e: string) => {
  const data = { ...props.section8DNELDMEL };
  data.ppm = e;

  emits('update:section8DNELDMEL', data);
};

const updateAmount = (e: string) => {
  const data = { ...props.section8DNELDMEL };
  data.amount = e;

  emits('update:section8DNELDMEL', data);
};

const updateOther = (e: string) => {
  const data = { ...props.section8DNELDMEL };
  data.other = e;

  emits('update:section8DNELDMEL', data);
};

const deleteData = (): void => {
  emits('deleteData');
};
</script>
