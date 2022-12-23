<template>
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
        <td v-if="!isEditing">
          <div>{{ manufacturer.phone }}</div>
        </td>
        <td v-else>
          <v-text-field
            :value="manufacturer.phone"
            @input="updatePhone"
            name="phone"
            label="製造者または輸入者の電話番号"
            type="text"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
import { PropType } from 'vue';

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

const emits = defineEmits<{
  (e: 'update:manufacturer', data: SdsSection1Manufacturer): void;
  (e: 'deleteData'): void;
}>();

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
const updatePhone = (e: string) => {
  const data = { ...props.manufacturer };
  data.phone = e;

  emits('update:manufacturer', data);
};
const deleteData = (): void => {
  emits('deleteData');
};
</script>
