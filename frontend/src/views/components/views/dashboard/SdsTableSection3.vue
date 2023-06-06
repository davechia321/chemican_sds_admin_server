<template>
  <v-form
    class="sds-table-section3"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="col-1 edit-button" v-if="isEditing && length >= 2"></td>
          <td class="content-item-title col-4">化学物質名</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="materialFormItems"
              :value="data.material_name"
              @change="updateMaterialName($event), updateMaterialList($event)"
              :rules="[required]"
              name="materialName"
              label="化学物質名"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            >
              <template v-slot:selection="comboboxActivator">
                <v-tooltip bottom>
                  <template v-slot:activator="tooltipActivator">
                    <v-chip
                      v-bind="{
                        ...comboboxActivator.attrs,
                        ...tooltipActivator.attrs,
                      }"
                      v-on="tooltipActivator.on"
                    >
                      <span>
                        {{ comboboxActivator.item }}
                      </span>
                    </v-chip>
                  </template>
                  <span>{{ comboboxActivator.item }}</span>
                </v-tooltip>
              </template>
            </v-combobox>
          </td>
        </tr>
        <tr>
          <td class="col-1 edit-button" v-if="isEditing && length >= 2"></td>
          <td class="content-item-title col-4">含有割合・含有量・濃度</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="textFormList"
              :value="data.concentration"
              @change="updateConcentration"
              :rules="[required]"
              name="concentration"
              label="含有割合・含有量・濃度"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
            />
          </td>
        </tr>
        <tr>
          <td class="col-1 edit-button" v-if="isEditing && length >= 2">
            <v-btn fab color="error" x-small @click="deleteData">
              <v-icon> mdi-minus </v-icon>
            </v-btn>
          </td>
          <td class="content-item-title col-4">
            官報公示番号・官報公示番号（化審法）・化審法番号
          </td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="textFormList"
              :value="encsNumberValue"
              @change="updateEncsNumber"
              :rules="[requiredSelection]"
              name="encsNumber"
              label="官報公示番号・官報公示番号（化審法）・化審法番号"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              :deletable-chips="isEditing"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1 edit-button" v-if="isEditing && length >= 2"></td>
          <td class="content-item-title col-4">
            官報公示番号（安衛法番号）・安衛法番号
          </td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="textFormList"
              :value="ishlNumberValue"
              @change="updateIshlNumber"
              :rules="[requiredSelection]"
              name="ishlNumber"
              label="官報公示番号（安衛法番号）・安衛法番号"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              multiple
              :deletable-chips="isEditing"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing && length >= 2"></td>
          <td class="content-item-title col-4">CAS番号</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :value="bindCas(data.sds_section3_cas_list)"
              :rules="[isNumberAndAlphabetsAndHyphenArray]"
              :items="casFormItems"
              @input="updateCas($event), updateCasList($event)"
              name="cas"
              label="CAS番号"
              :clearable="isEditing"
              chips
              multiple
              hint="1つのCAS番号を入力し終えたら、Enterを押して確定してください。"
            >
              <template v-slot:selection="comboboxActivator">
                <v-tooltip bottom>
                  <template v-slot:activator="tooltipActivator">
                    <v-chip
                      v-bind="{
                        ...comboboxActivator.attrs,
                        ...tooltipActivator.attrs,
                      }"
                      v-on="tooltipActivator.on"
                      :close="isEditing"
                      @click:close="
                        comboboxActivator.parent.selectItem(
                          comboboxActivator.item
                        )
                      "
                    >
                      <span>
                        {{ comboboxActivator.item }}
                      </span>
                    </v-chip>
                  </template>
                  <span>{{ comboboxActivator.item }}</span>
                </v-tooltip>
              </template>
            </v-combobox>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </v-form>
</template>

<script setup lang="ts">
import { PropType, computed, onMounted, ref } from 'vue';
import { uniqBy } from 'lodash';

import { FormItem } from '@/interfaces/lib/model';
import { textFormList } from '@/lib/formItem';
import {
  isNumberAndAlphabetsAndHyphenArray,
  required,
  requiredSelection,
} from '@/lib/rule';

export interface SdsSection3 {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  sds_id: string;
  sds_product_id: number;
  sds_section3_cas_list: Array<SdsSection3Cas>;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

export interface SdsSection3Cas {
  id: number;
  cas_number: string;
  sds_id: string;
  sds_section3_id: number;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  data: {
    type: Object as PropType<SdsSection3>,
    required: true,
    default: () => {},
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  length: {
    type: Number,
    default: 0,
  },
  materialFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
  casFormItems: {
    type: Array as PropType<Array<FormItem>>,
    value: () => [],
    required: true,
  },
});

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:data', data: SdsSection3): void;
  (e: 'update:materialFormItems', data: Array<FormItem>): void;
  (e: 'update:casFormItems', data: Array<FormItem>): void;
  (e: 'deleteData'): void;
}>();

const form = ref<any | null>(null);
const isValid = ref<boolean>(false);

const bindCas = (casList: Array<SdsSection3Cas>): Array<string> => {
  return casList.map((x: SdsSection3Cas) => {
    return x.cas_number;
  });
};

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateMaterialName = (e: null | string | FormItem) => {
  const data = { ...props.data };
  if (e == null) {
    data.material_name = '-';
  } else if (typeof e == 'string') {
    data.material_name = e;
  } else if (e?.text) {
    data.material_name = e.text;
  } else {
    data.material_name = '-';
  }

  emits('update:data', data);
};

const updateMaterialList = (e: null | string | FormItem) => {
  const data = [...props.materialFormItems];
  if (typeof e == 'string') {
    data.push({
      text: e,
      value: e,
    });
  } else if (e?.text) {
    data.push({
      text: String(e.value),
      value: e.value,
    });
  }

  emits('update:materialFormItems', uniqBy(data, 'value'));
};

const updateConcentration = (e: null | string | FormItem) => {
  const data = { ...props.data };
  if (e == null) {
    data.concentration = '-';
  } else if (typeof e == 'string') {
    data.concentration = e;
  } else if (e?.text) {
    data.concentration = e.text;
  } else {
    data.concentration = '-';
  }

  emits('update:data', data);
};

const encsNumberValue = computed((): Array<string> => {
  const encs = props.data.encs_number;

  return encs.split('|').filter((x) => x != '');
});

const ishlNumberValue = computed((): Array<string> => {
  const ishl = props.data.ishl_number;

  return ishl.split('|').filter((x) => x != '');
});

const updateEncsNumber = (e: Array<string | FormItem>) => {
  const data = { ...props.data };
  const encsList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });
  data.encs_number = encsList.join('|');

  emits('update:data', data);
};

const updateIshlNumber = (e: Array<string | FormItem>) => {
  const data = { ...props.data };
  const ishlList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });
  data.ishl_number = ishlList.join('|');

  emits('update:data', data);
};

const updateCas = (e: Array<string | FormItem>) => {
  const data = { ...props.data };
  const cas: Array<SdsSection3Cas> = e.map((i: string | FormItem) => {
    return {
      id: 0,
      cas_number: i?.value ?? i,
      sds_id: '',
      sds_section3_id: 0,
      created_at: '',
      updated_at: '',
      deleted_at: '',
      sds_section8_acgih_list: [],
      sds_section8_jsoh_list: [],
      sds_section8_dnel_dmel_list: [],
      sds_section15_list: [],
    };
  });
  data.sds_section3_cas_list = cas;
  emits('update:data', data);
};

const updateCasList = (e: Array<string | FormItem>) => {
  const data = [...props.casFormItems];

  for (const item of e) {
    if (typeof item == 'string') {
      data.push({
        text: item,
        value: item,
      });
    } else if (item.value) {
      data.push({
        text: String(item.value),
        value: item.value,
      });
    }
  }

  emits('update:casFormItems', uniqBy(data, 'value'));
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

<style scoped>
.v-select__selections {
  overflow: scroll;
  flex-wrap: nowrap;
}
.v-chip {
  overflow: scroll;
  flex-wrap: nowrap;
}
</style>
