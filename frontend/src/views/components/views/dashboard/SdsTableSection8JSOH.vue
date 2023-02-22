<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">許容濃度</td>
        <td v-if="!isEditing">
          <div>{{ section8JSOH.category_concentration }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8JSOHCategoryConcentrationList"
            :value="section8JSOH.category_concentration"
            @change="updateCategoryConcentration"
            name="categoryConcentration"
            label="許容濃度"
            type="text"
            hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            chips
          />
        </td>
      </tr>
      <tr>
        <td class="col-1" v-if="isEditing && length >= 2"></td>
        <td class="content-item-title col-4">粉塵の区分</td>
        <td v-if="!isEditing">
          <div>{{ section8JSOH.category_dust }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8JSOHCategoryDustList"
            :value="section8JSOH.category_dust"
            @change="updateCategoryDust"
            name="categoryDust"
            label="粉塵の区分"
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
        <td class="content-item-title col-4">吸引性区分</td>
        <td v-if="!isEditing">
          <div>{{ section8JSOH.category_dust_respirable }}</div>
        </td>
        <td v-else>
          <v-combobox
            :items="section8JSOHCategoryDustRespirableList"
            :value="section8JSOH.category_dust_respirable"
            @change="updateCategoryDustRespirable"
            name="categoryDustRespirable"
            label="吸引性区分"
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
          <div>{{ section8JSOH.ppm }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8JSOH.ppm"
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
          <div>{{ section8JSOH.amount }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8JSOH.amount"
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
          <div>{{ section8JSOH.other }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="section8JSOH.other"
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
  section8JSOHCategoryConcentrationList,
  section8JSOHCategoryDustList,
  section8JSOHCategoryDustRespirableList,
} from '@/lib/formItem';
import { FormItem } from '@/interfaces/lib/model';

export interface SdsSection8JSOH {
  id: number;
  sds_id: string;
  sds_product_id: string;
  category_concentration: string;
  category_dust: string;
  category_dust_respirable: string;
  ppm: string;
  amount: string;
  other: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  section8JSOH: {
    type: Object as PropType<SdsSection8JSOH>,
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
  (e: 'update:section8JSOH', data: SdsSection8JSOH): void;
  (e: 'deleteData'): void;
}>();

const updateCategoryConcentration = (e: string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (typeof e == 'string') {
    data.category_concentration = e;
  } else if (e?.text) {
    data.category_concentration = e.text;
  } else {
    data.category_concentration = '';
  }

  emits('update:section8JSOH', data);
};

const updateCategoryDust = (e: string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (typeof e == 'string') {
    data.category_dust = e;
  } else if (e?.text) {
    data.category_dust = e.text;
  } else {
    data.category_dust = '';
  }

  emits('update:section8JSOH', data);
};

const updateCategoryDustRespirable = (e: string | FormItem) => {
  const data = { ...props.section8JSOH };

  if (typeof e == 'string') {
    data.category_dust_respirable = e;
  } else if (e?.text) {
    data.category_dust_respirable = e.text;
  } else {
    data.category_dust_respirable = '';
  }

  emits('update:section8JSOH', data);
};

const updatePpm = (e: string) => {
  const data = { ...props.section8JSOH };
  data.ppm = e;

  emits('update:section8JSOH', data);
};

const updateAmount = (e: string) => {
  const data = { ...props.section8JSOH };
  data.amount = e;

  emits('update:section8JSOH', data);
};

const updateOther = (e: string) => {
  const data = { ...props.section8JSOH };
  data.other = e;

  emits('update:section8JSOH', data);
};

const deleteData = (): void => {
  emits('deleteData');
};
</script>
