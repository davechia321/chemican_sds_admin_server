<template>
  <v-form v-model="isValid" @input="updateIsValid" ref="form">
    <v-simple-table class="pl-5 pr-5 pb-5" style="position: relative">
      <v-overlay absolute :value="!!section8.deleted_at" opacity="0.2"
        >削除するアイテム</v-overlay
      >
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing">
            <v-dialog v-model="deleteSection8Modal" width="500">
              <template v-slot:activator="dialogActivator">
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="openDeleteSection8Modal"
                  v-on="dialogActivator.on"
                  v-bind="dialogActivator.attrs"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  第8章の皮膚の保護具の情報のデータを削除しますか
                </v-card-title>

                <v-divider></v-divider>

                <v-card-text>
                  「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
                  <p>削除するデータ</p>
                  皮膚の保護具: {{ section8.skin_protection }}<br />
                </v-card-text>

                <v-card-actions>
                  <v-btn
                    color="error"
                    text
                    @click="deleteData(), closeDeleteSection8Modal()"
                  >
                    削除する
                  </v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="gray" text @click="closeDeleteSection8Modal">
                    キャンセル
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
          </td>
          <td class="content-item-title col-4">皮膚の保護具</td>
          <td>
            <v-combobox
              :items="skinProtectionList"
              :value="section8.skin_protection"
              :rules="[hasNoNullText, required]"
              :readonly="!isEditing"
              @change="updateSkinProtection"
              name="skinProtection"
              label="皮膚の保護具"
              chips
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            />
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { PropType, ref, onMounted } from 'vue';

import { skinProtectionList } from '@/lib/formItem';
import { required, hasNoNullText } from '@/lib/rule';
import { FormItem } from '@/interfaces/lib/model';

export interface SdsSection8 {
  id: number;
  sds_id: string;
  skin_protection: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  section8: {
    type: Object as PropType<SdsSection8>,
    required: true,
    default: () => {},
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:section8', data: SdsSection8): void;
}>();

const form = ref<any | null>(null);
const isValid = ref<boolean>(false);
const deleteSection8Modal = ref<boolean>(false);

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateSkinProtection = (e: string | FormItem) => {
  const data = { ...props.section8 };

  if (e == null) {
    data.skin_protection = '-';
  } else if (typeof e == 'string') {
    data.skin_protection = e;
  } else if (e?.text) {
    data.skin_protection = e.text;
  } else {
    data.skin_protection = '';
  }
  emits('update:section8', data);
};

const deleteData = (): void => {
  const data = { ...props.section8 };
  data.deleted_at = DateTime.local().toString();

  emits('update:section8', data);
};

const openDeleteSection8Modal = (): void => {
  deleteSection8Modal.value = true;
};

const closeDeleteSection8Modal = (): void => {
  deleteSection8Modal.value = false;
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
