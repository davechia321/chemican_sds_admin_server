<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key, index) in data">
        <!-- 削除ボタン -->
        <td class="col-1" v-if="isEditing && key == '10' && length >= 2">
          <v-btn fab color="error" x-small @click="deleteData">
            <v-icon> mdi-minus </v-icon>
          </v-btn>
        </td>
        <td class="col-1" v-else-if="isEditing"></td>
        <!-- 削除ボタンここまで -->

        <!-- 表の左側のラベル -->
        <td v-if="key != '11'" class="content-item-title col-4">
          {{ LABEL_DICT[value.label] }}
        </td>
        <td v-else class="content-item-title col-4">
          {{ LABEL_DICT['11_CAS_number'] }}
        </td>
        <!-- 表の左側のラベルここまで -->

        <!-- 表の右側: 非編集時の表示 -->
        <td v-if="!isEditing">
          <div v-if="key == '11'">
            <v-chip label small v-for="key in bindCas(value)" class="mx-1 my-1">
              <strong>{{ key }}</strong>
            </v-chip>
          </div>
          <div v-else>{{ value.text }}</div>
        </td>
        <!-- 表の右側: 非編集時の表示ここまで -->

        <!-- 表の右側: 編集時 -->
        <td v-else>
          <v-text-field
            v-if="key == '9'"
            :value="value.text"
            @input="updateName($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
          <v-text-field
            v-if="key == '10'"
            :value="value.text"
            @input="updateCscl($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
          <v-combobox
            v-if="key == '11'"
            :value="bindCas(value)"
            @input="updateCas($event)"
            name="cas"
            :label="LABEL_DICT['11_CAS_number']"
            clearable
            chips
            deletable-chips
            multiple
            hint="1つのCAS番号を入力し終えたら、Enterを押して確定してください。"
          />
          <v-text-field
            v-if="key == '12'"
            :value="value.text"
            @input="updatePercentage($event)"
            name="name"
            :label="LABEL_DICT[value.label]"
            type="text"
          />
        </td>
        <!-- 表の右側: 編集時ここまで -->
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { LABEL_DICT } from '@/lib/constant';

export interface SdsDataDetail {
  text: string;
  section: number;
  label: string;
  page: number;
  bbox: Array<number>;
}

defineProps({
  data: {
    type: Object,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  length: {
    type: Number,
    default: 0,
  },
});

const emits = defineEmits<{
  (e: 'update:name', data: Object): void;
  (e: 'update:cscl', data: Object): void;
  (e: 'update:cas', data: Array<SdsDataDetail>): void;
  (e: 'update:percentage', data: Object): void;
  (e: 'deleteData'): void;
}>();

const bindCas = (casList: Array<SdsDataDetail>): Array<string> => {
  return casList.map((x: SdsDataDetail) => {
    return x.text;
  });
};

const updateName = (e: string) => {
  emits('update:name', e);
};
const updateCscl = (e: string) => {
  emits('update:cscl', e);
};
const updateCas = (e: Array<string>) => {
  const emitData: Array<SdsDataDetail> = e.map((text: string) => {
    return {
      text: text,
      section: 3,
      label: '11_CAS_number',
      page: 0,
      bbox: [0, 0, 0, 0],
    };
  });
  emits('update:cas', emitData);
};
const updatePercentage = (e: string) => {
  emits('update:percentage', e);
};
const deleteData = (): void => {
  emits('deleteData');
};
</script>
