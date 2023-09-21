<template>
  <v-form
    class="sds-table-section1"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table class="pl-5 pr-5 pb-5" style="position: relative">
      <v-overlay absolute :value="!!importer.deleted_at" opacity="0.2"
        >削除するアイテム</v-overlay
      >
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">
            製造者または輸入者の名称
            <v-avatar size="20" color="primary" style="color: white;">{{ index + 1 }}</v-avatar>
          </td>
          <td v-if="!isEditing">
            <div>{{ importer.name }}</div>
          </td>
          <td v-else>
            <v-text-field
              :value="importer.name"
              :rules="[hasNoNullText]"
              @input="updateName"
              name="name"
              label="製造者または輸入者の名称"
              type="text"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing">
            <v-dialog v-model="deleteSection1Modal" width="500">
              <template v-slot:activator="dialogActivator">
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="openDeleteSection1Modal"
                  v-on="dialogActivator.on"
                  v-bind="dialogActivator.attrs"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  第1章の輸入者・販売者情報のデータを削除しますか
                </v-card-title>

                <v-divider></v-divider>

                <v-card-text>
                  「削除する」をクリックして、「保存」をすると、データベースからデータが削除されます。<br />
                  <p>削除するデータ</p>
                  名前: {{ importer.name }}<br />
                  電話番号: {{ importer.phone }}<br />
                  住所: {{ importer.address }}<br />
                </v-card-text>

                <v-card-actions>
                  <v-btn
                    color="error"
                    text
                    @click="deleteData(), closeDeleteSection1Modal()"
                  >
                    削除する
                  </v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="gray" text @click="closeDeleteSection1Modal">
                    キャンセル
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
          </td>
          <td class="content-item-title col-4">製造者または輸入者の住所</td>
          <td v-if="!isEditing">
            <div>{{ importer.address }}</div>
          </td>
          <td v-else>
            <v-text-field
              :value="importer.address"
              :rules="[hasNoNullText]"
              @input="updateAddress"
              name="address"
              label="製造者または輸入者の住所"
              type="text"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">製造者または輸入者の電話番号</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="textFormList"
              :value="phoneValue"
              @change="updatePhone"
              :rules="[hasNoNullTextArray, requiredSelection, isNumberAndHyphenArray]"
              name="phone"
              label="製造者または輸入者の電話番号(キーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="製造者または輸入者の電話番号(キーボード入力後、Enterキーを押すと複数の値を入力できます)"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">製造者または輸入者のEmail</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="textFormList"
              :value="emailValue"
              @change="updateEmail"
              :rules="[requiredSelection]"
              name="email"
              label="製造者または輸入者のEmail(キーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="製造者または輸入者のEmail(キーボード入力後、Enterキーを押すと複数の値を入力できます)"
              chips
              multiple
              deletable-chips
            />
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { computed, onMounted, PropType, ref, onUpdated } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import { textFormList } from '@/lib/formItem';
import {
  isNumberAndHyphenArray,
  hasNoNullText,
  hasNoNullTextArray,
  requiredSelection,
} from '@/lib/rule';

export interface SdsSection1Importer {
  id: number;
  sds_id: string;
  sds_product_id: number;
  name: string;
  address: string;
  phone: string;
  email: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  importer: {
    type: Object as PropType<SdsSection1Importer>,
    required: true,
    default: () => {},
  },
  index: {
    type: Number,
    required: true,
    default: 0,
  },
});

const isValid = ref<boolean>(false);
const form = ref<any | null>(null);
const deleteSection1Modal = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:importer', data: SdsSection1Importer): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateName = (e: string) => {
  const data = { ...props.importer };
  data.name = e;

  emits('update:importer', data);
};
const updateAddress = (e: string) => {
  const data = { ...props.importer };
  data.address = e;

  emits('update:importer', data);
};
const phoneValue = computed((): Array<string> => {
  const phone = props.importer.phone;

  return phone.split('|').filter((x) => x !== '');
});
const emailValue = computed((): Array<string> => {
  const email = props.importer.email;

  return email.split('|').filter((x) => x !== '');
});

const updatePhone = (e: Array<null | FormItem | string>) => {
  const phone = e.map((item) => {
    if (item == null) {
      return '-';
    } else if (typeof item == 'string') {
      return item;
    } else if (item?.value) {
      return item.value;
    } else {
      return '-';
    }
  });

  const data = { ...props.importer };
  data.phone = phone.join('|');

  emits('update:importer', data);
};

const updateEmail = (e: Array<null | FormItem | string>) => {
  const email = e.map((item) => {
    if (item == null) {
      return '-';
    } else if (typeof item == 'string') {
      return item;
    } else if (item?.value) {
      return item.value;
    } else {
      return '-';
    }
  });

  const data = { ...props.importer };
  data.email = email.join('|');

  emits('update:importer', data);
};

const deleteData = (): void => {
  const data = { ...props.importer };
  data.deleted_at = DateTime.local().toString();

  emits('update:importer', data);
};

const openDeleteSection1Modal = (): void => {
  deleteSection1Modal.value = true;
};

const closeDeleteSection1Modal = (): void => {
  deleteSection1Modal.value = false;
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});

onUpdated((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
