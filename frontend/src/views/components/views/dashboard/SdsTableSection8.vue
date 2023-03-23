<template>
  <v-form v-model="isValid" @input="updateIsValid" ref="form">
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing">
            <v-btn fab color="error" x-small @click="deleteData">
              <v-icon> mdi-minus </v-icon>
            </v-btn>
          </td>
          <td class="content-item-title col-4">皮膚の保護具</td>
          <td>
            <v-combobox
              :items="skinProtectionList"
              :value="section8.skin_protection"
              :rules="[required]"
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
import { PropType, ref, onMounted } from 'vue';

import { skinProtectionList } from '@/lib/formItem';
import { required } from '@/lib/rule';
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
  (e: 'deleteData'): void;
}>();

const form = ref<any | null>(null);
const isValid = ref<boolean>(false);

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
  emits('deleteData');
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
