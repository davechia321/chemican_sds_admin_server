<template>
  <v-form
    class="sds-table-section3"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table class="pl-5 pr-5 pb-5" style="position: relative">
      <v-overlay absolute :value="!!data.deleted_at" opacity="0.2"
        >削除するアイテム</v-overlay
      >
      <tbody>
        <tr>
          <td class="col-1 edit-button" v-if="isEditing"></td>
          <td class="content-item-title col-4">
            化学物質名
            <v-avatar size="20" color="primary" style="color: white;">{{ index + 1 }}</v-avatar>
          </td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="materialFormItems"
              :value="data.material_name"
              @change="updateMaterialName($event), updateMaterialList($event)"
              :rules="[hasNoNullText, required]"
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
          <td class="col-1 edit-button" v-if="isEditing"></td>
          <td class="content-item-title col-4">含有割合・含有量・濃度</td>
          <td v-if="isEditing">
            <v-row>
              <v-col cols="12">
                <v-range-slider
                  v-model="concentrationValue"
                  :max="100"
                  :min="0"
                  hide-details
                  readonly
                  class="align-center"
                  step="0.0001"
                >
                  <template v-slot:prepend>
                    <v-text-field
                      :value="data.concentration_min"
                      class="mt-0 pt-0"
                      hide-details
                      single-line
                      type="number"
                      min="0"
                      max="100"
                      style="width: 100px"
                      readonly
                      @input="updateConcentrationMin"
                      :suffix="data.concentration_inequarity_sign_min + data.concentration_unit"
                    ></v-text-field>
                  </template>
                  <template v-slot:append>
                    <v-text-field
                      :value="data.concentration_max"
                      class="mt-0 pt-0"
                      hide-details
                      single-line
                      type="number"
                      style="width: 100px"
                      min="0"
                      max="100"
                      readonly
                      @input="updateConcentrationMax"
                      :suffix="data.concentration_unit"
                      :prefix="data.concentration_inequarity_sign_max"
                    ></v-text-field>
                  </template>
                </v-range-slider>
              </v-col>
            </v-row>
            <v-row>
              <v-col cols="3">
                <v-text-field
                  :readonly="!isEditing"
                  :value="data.concentration_min"
                  @change="updateConcentrationMin"
                  name="concentrationMin"
                  label="最小値"
                  type="number"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                  :suffix="data.concentration_unit"
                />
              </v-col>
              <v-col cols="2">
                <v-combobox
                  :readonly="!isEditing"
                  :items="inequaritySignListMin"
                  :value="data.concentration_inequarity_sign_min"
                  @change="updateConcentrationInequaritySignMin"
                  name="concentrationInequaritySignMin"
                  label="最小値の記号"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                />
              </v-col>
              <v-col cols="2">
                <v-combobox
                  :readonly="!isEditing"
                  :items="inequaritySignListMax"
                  :value="data.concentration_inequarity_sign_max"
                  @change="updateConcentrationInequaritySignMax"
                  name="concentrationInequaritySignMax"
                  label="最大値の記号"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                />
              </v-col>
              <v-col cols="3">
                <v-text-field
                  :readonly="!isEditing"
                  :value="data.concentration_max"
                  :suffix="data.concentration_unit"
                  @change="updateConcentrationMax"
                  name="concentrationMax"
                  label="最大値"
                  type="number"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                />
              </v-col>
              <v-col cols="2">
                <v-combobox
                  :readonly="!isEditing"
                  :items="unitList"
                  :value="data.concentration_unit"
                  @change="updateConcentrationUnit"
                  name="unit"
                  label="単位"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                />
              </v-col>
            </v-row>
          </td>
          <td v-else>
            {{ data.concentration_min }}
            {{ data.concentration_unit }}
            {{ data.concentration_inequarity_sign_min }}
            &nbsp;x&nbsp;
            {{ data.concentration_inequarity_sign_max }}
            {{ data.concentration_max }}
            {{ data.concentration_unit }}
          </td>
        </tr>
        <tr>
          <td class="col-1 edit-button" v-if="isEditing"></td>
          <td class="content-item-title col-4">含有割合・含有量・濃度の備考欄</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="textFormList"
              :value="data.concentration"
              @change="updateConcentration"
              :rules="[hasNoNullText, required]"
              name="concentration"
              label="含有割合・含有量・濃度"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
            />
          </td>
        </tr>
        <tr>
          <td class="col-1 edit-button" v-if="isEditing">
            <v-dialog v-model="deleteSection3Modal" width="500">
              <template v-slot:activator="dialogActivator">
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="openDeleteSection3Modal"
                  v-on="dialogActivator.on"
                  v-bind="dialogActivator.attrs"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  第3章の化学物質情報のデータを削除しますか
                </v-card-title>

                <v-divider></v-divider>

                <v-card-text>
                  「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
                  <p>削除するデータ</p>
                  化学物質名: {{ data.material_name }}<br />
                  含有割合・含有量・濃度: {{ data.concentration }}<br />
                  官報公示番号・官報公示番号（化審法）・化審法番号:
                  {{ data.encs_number }}<br />
                  官報公示番号（安衛法番号）・安衛法番号: {{ data.ishl_number
                  }}<br />
                  CAS番号:
                  {{
                    data.sds_section3_cas_list
                      .map((x) => x.cas_number)
                      .join(', ')
                  }}<br />
                </v-card-text>

                <v-card-actions>
                  <v-btn
                    color="error"
                    text
                    @click="deleteData(), closeDeleteSection3Modal()"
                  >
                    削除する
                  </v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="gray" text @click="closeDeleteSection3Modal">
                    キャンセル
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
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
              :rules="[hasNoNullTextArray, requiredSelection]"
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
          <td class="col-1 edit-button" v-if="isEditing"></td>
          <td class="content-item-title col-4">
            官報公示番号（安衛法番号）・安衛法番号
          </td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="textFormList"
              :value="ishlNumberValue"
              @change="updateIshlNumber"
              :rules="[hasNoNullTextArray, requiredSelection]"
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
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">CAS番号</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :value="bindCas(data.sds_section3_cas_list)"
              :rules="[hasNoNullTextArray, isNumberAndAlphabetsAndHyphenArray]"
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
import { DateTime } from 'luxon';
import { PropType, computed, onMounted, ref } from 'vue';
import { uniqBy } from 'lodash';

import { FormItem } from '@/interfaces/lib/model';
import { textFormList, inequaritySignListMin, inequaritySignListMax, unitList } from '@/lib/formItem';
import {
  isNumberAndAlphabetsAndHyphenArray,
  required,
  requiredSelection,
  hasNoNullText,
  hasNoNullTextArray,
} from '@/lib/rule';

export interface SdsSection3 {
  id: number;
  material_name: string;
  concentration: string;
  encs_number: string;
  ishl_number: string;
  concentration_inequarity_sign_min: string;
  concentration_inequarity_sign_max: string;
  concentration_unit: string;
  concentration_min: number | null;
  concentration_max: number | null;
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
  index: {
    type: Number,
    required: true,
    default: 0,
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
const deleteSection3Modal = ref<boolean>(false);

const openDeleteSection3Modal = (): void => {
  deleteSection3Modal.value = true;
};

const closeDeleteSection3Modal = (): void => {
  deleteSection3Modal.value = false;
};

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

const updateConcentrationMin = (e: null | string) => {
  const data = { ...props.data };
  data.concentration_min = Number(e ?? 0);

  emits('update:data', data);
};

const updateConcentrationMax = (e: null | string) => {
  const data = { ...props.data };
  data.concentration_max = Number(e ?? 0);

  emits('update:data', data);
};

const updateConcentrationInequaritySignMin = (e: null | string | FormItem) => {
  const data = { ...props.data };
  data.concentration_inequarity_sign_min = e?.value ?? e ?? '';

  emits('update:data', data);
};

const updateConcentrationInequaritySignMax = (e: null | string | FormItem) => {
  const data = { ...props.data };
  data.concentration_inequarity_sign_max = e?.value ?? e ?? '';

  emits('update:data', data);
};

const updateConcentrationUnit = (e: null | string | FormItem) => {
  const data = { ...props.data };
  data.concentration_unit = e?.value ?? e ?? '';

  emits('update:data', data);
};

const concentrationValue = computed({
  get: () => {
    return [props.data.concentration_min, props.data.concentration_max];
  },
  set: (value) => {
    const data = { ...props.data };
    data.concentration_min = Number(value[0]);
    data.concentration_max = Number(value[1]);

    emits('update:data', data);
  },
});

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
      sds_id: data.sds_id,
      sds_section3_id: data.id,
      created_at: '',
      updated_at: '',
      deleted_at: null,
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
  const data = { ...props.data };

  const deleted_at = DateTime.local().toString();
  data.deleted_at = deleted_at;
  for (const cas of data.sds_section3_cas_list) {
    cas.deleted_at = deleted_at;
  }

  emits('update:data', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
