<template>
  <v-form
    class="sds-table-section1"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing && length >= 2"></td>
          <td class="content-item-title col-4">製造者または輸入者の名称</td>
          <td v-if="!isEditing">
            <div>{{ manufacturer.name }}</div>
          </td>
          <td v-else>
            <v-text-field
              :value="manufacturer.name"
              @input="updateName"
              name="name"
              label="製造者または輸入者の名称"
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
          <td class="content-item-title col-4">製造者または輸入者の住所</td>
          <td v-if="!isEditing">
            <div>{{ manufacturer.address }}</div>
          </td>
          <td v-else>
            <v-text-field
              :value="manufacturer.address"
              @input="updateAddress"
              name="address"
              label="製造者または輸入者の住所"
              type="text"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing && length >= 2"></td>
          <td class="content-item-title col-4">製造者または輸入者の電話番号</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="textFormList"
              :value="phoneValue"
              @change="updatePhone"
              :rules="[requiredSelection, isNumberAndHyphenArray]"
              name="phone"
              label="製造者または輸入者の電話番号(キーボード入力後、Enterキーを押すと複数の値を入力できます)"
              hint="製造者または輸入者の電話番号(キーボード入力後、Enterキーを押すと複数の値を入力できます)"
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
import { FormItem } from '@/interfaces/lib/model';
import { textFormList } from '@/lib/formItem';
import { isNumberAndHyphenArray, requiredSelection } from '@/lib/rule';
import { computed, onMounted, PropType, ref, onUpdated } from 'vue';

export interface SdsSection1Manufacturer {
  id: number;
  sds_id: string;
  sds_product_id: number;
  name: string;
  address: string;
  phone: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  length: {
    type: Number,
    default: 0,
  },
  manufacturer: {
    type: Object as PropType<SdsSection1Manufacturer>,
    required: true,
    default: () => {},
  },
});

const isValid = ref<boolean>(false);
const form = ref<any | null>(null);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:manufacturer', data: SdsSection1Manufacturer): void;
  (e: 'deleteData'): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateName = (e: string) => {
  const data = { ...props.manufacturer };
  data.name = e;

  emits('update:manufacturer', data);
};
const updateAddress = (e: string) => {
  const data = { ...props.manufacturer };
  data.address = e;

  emits('update:manufacturer', data);
};
const phoneValue = computed((): Array<string> => {
  const phone = props.manufacturer.phone;

  return phone.split('|').filter((x) => x !== '');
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

  const data = { ...props.manufacturer };
  data.phone = phone.join('|');

  emits('update:manufacturer', data);
};
const deleteData = (): void => {
  emits('deleteData');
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
