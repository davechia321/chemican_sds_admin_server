<template>
  <v-form v-model="isValid" @input="updateIsValid" ref="form">
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="content-item-title col-4">UN番号</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :rules="[hasNoNullText, requiredSelection, isNumberAndAlphabetsAndHyphenArray]"
              :items="textFormList"
              :value="unNumberValue"
              @change="updateUnNumber"
              name="name"
              label="UN番号"
              type="text"
              :hint="hint"
              chips
              multiple
            >
              <template v-slot:selection="{ attrs, item, parent, selected }">
                <v-chip
                  v-bind="attrs"
                  :input-value="selected"
                  small
                  :close="isEditing"
                  :readonly="!isEditing"
                  @click:close="parent.selectItem(item)"
                >
                  <span class="pr-2">
                    {{ item }}
                  </span>
                </v-chip>
              </template>
            </v-combobox>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </v-form>
</template>

<script setup lang="ts">
import { ref, computed, onMounted } from 'vue';

import {
  hasNoNullText,
  requiredSelection,
  isNumberAndAlphabetsAndHyphenArray,
} from '@/lib/rule';
import { textFormList } from '@/lib/formItem';
import { FormItem } from '@/interfaces/lib/model';

const props = defineProps({
  unNumber: {
    type: String,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const form = ref<any | null>(null);
const isValid = ref<boolean>(false);
const hint = '入力後にEnterキーを押すと複数の値を入力できます';

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:unNumber', data: string): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const unNumberValue = computed(() => {
  return props.unNumber.split('|').filter((x) => x !== '');
});

const updateUnNumber = (e: Array<string | FormItem>) => {
  const data = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return item.value;
    }
  });

  emits('update:unNumber', data.join('|'));
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
