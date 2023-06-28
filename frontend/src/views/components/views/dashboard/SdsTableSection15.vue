<template>
  <v-form
    class="sds-table-section15"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table
      class="pl-5 pr-5 pb-5"
      :class="isEditing ? 'editable' : 'non-editable'"
      style="position: relative"
    >
      <v-overlay absolute :value="!!section15.deleted_at" opacity="0.2"
        >削除するアイテム</v-overlay
      >
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">
            関連する成分及びCAS番号
            <v-avatar size="20" color="primary" style="color: white;">{{ index + 1 }}</v-avatar>
          </td>
          <td>
            <v-row
              v-for="(material, i) in section15.material_list"
              style="position: relative"
            >
              <v-overlay absolute :value="!!material.deleted_at" opacity="0.2"
                >削除するアイテム</v-overlay
              >
              <v-col
                cols="1"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="
                    updateSelectedMaterialIndex(i),
                      openDeleteSection15MaterialModal()
                  "
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="materialFormItems"
                  :value="material.material_name"
                  :rules="[hasNoNullText, required]"
                  @change="
                    updateMaterialName($event, i), updateMaterialList($event)
                  "
                  name="material_name"
                  label="成分名"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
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
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :disabled="!isEditing || !material.material_name"
                  :items="casFormItems"
                  :value="convCasList(material.cas_list, i)"
                  :rules="[hasNoNullTextArray, isNumberAndAlphabetsAndHyphenArray]"
                  @change="updateCasNumber($event, i), updateCasList($event)"
                  name="casNumber"
                  label="CAS番号"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                  multiple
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
              </v-col>
            </v-row>
            <v-row v-if="isEditing">
              <v-col cols="12" class="d-flex justify-center align-center">
                <v-btn fab color="primary" x-small @click="addMaterial">
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-col>
            </v-row>
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing">
            <v-dialog v-model="deleteSection15Modal" width="500">
              <template v-slot:activator="dialogActivator">
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="openDeleteSection15Modal"
                  v-on="dialogActivator.on"
                  v-bind="dialogActivator.attrs"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  第15章のデータを削除しますか
                </v-card-title>

                <v-divider></v-divider>

                <v-card-text>
                  「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
                  <p>削除するデータ</p>
                  成分名及びCAS:
                  {{
                    section15.material_list
                      .map(
                        (x) =>
                          `${x.material_name}(${x.cas_list
                            .map((y) => y.cas_number)
                            .join(',')})`
                      )
                      .join(', ')
                  }}<br />
                  区分: {{ section15.applicable ? '該当' : '非該当' }}<br />
                  区分: {{ section15.law }}<br />
                  区分: {{ section15.regulation1 }}<br />
                  区分: {{ section15.regulation2 }}<br />
                  区分: {{ section15.regulation3 }}<br />
                  区分: {{ section15.regulation4 }}<br />
                </v-card-text>

                <v-card-actions>
                  <v-btn
                    color="error"
                    text
                    @click="deleteData(), closeDeleteSection15Modal()"
                  >
                    削除する
                  </v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="gray" text @click="closeDeleteSection15Modal">
                    キャンセル
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
          </td>
          <td class="content-item-title col-4">法令</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section15List"
              :value="section15.law"
              :rules="[hasNoNullText, required]"
              @change="updateLaw"
              name="law"
              label="法令"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
            >
              <template v-slot:selection="{ item, index }">
                <v-chip
                  v-show="item"
                  :key="index"
                  :input-value="index === item"
                  :disabled="!isEditing"
                  :class="{ 'opacity-1': !isEditing }"
                  @click:close="deleteSelectedLaw(index)"
                >
                  {{ extractJapaneseLawName(item) }}
                  <v-icon small @click.stop="deleteSelectedLaw(index)"
                    >mdi-close</v-icon
                  >
                </v-chip>
              </template></v-combobox
            >
          </td>
        </tr>
        <tr v-if="section15.applicable && section15.law">
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">細則1</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="selectedLawChildren"
              :value="section15.regulation1"
              :rules="[hasNoNullText]"
              @change="updateRegulation1"
              name="regulation1"
              label="細則1"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
            >
              <template v-slot:selection="{ item, index }">
                <v-chip
                  v-show="item"
                  :key="index"
                  :input-value="index === item"
                  :disabled="!isEditing"
                  :class="{ 'opacity-1': !isEditing }"
                  @click:close="deleteSelectedRegulation1(index)"
                >
                  {{ extractJapaneseRegulationName(item) }}
                  <v-icon small @click.stop="deleteSelectedRegulation1(index)"
                    >mdi-close</v-icon
                  >
                </v-chip>
              </template></v-combobox
            >
          </td>
        </tr>
        <tr v-if="section15.applicable && section15.regulation1">
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">細則2</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="selectedRegulation1Children"
              :value="section15.regulation2"
              :rules="[hasNoNullText]"
              @change="updateRegulation2"
              name="regulation2"
              label="細則2"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              ><template v-slot:selection="{ item, index }">
                <v-chip
                  v-show="item"
                  :key="index"
                  :input-value="index === item"
                  :disabled="!isEditing"
                  :class="{ 'opacity-1': !isEditing }"
                  @click:close="deleteSelectedRegulation2(index)"
                >
                  {{ extractJapaneseRegulationName(item) }}
                  <v-icon small @click.stop="deleteSelectedRegulation2(index)"
                    >mdi-close</v-icon
                  >
                </v-chip>
              </template></v-combobox
            >
          </td>
        </tr>
        <tr v-if="section15.applicable && section15.regulation2">
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">細則3</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="[]"
              :rules="[hasNoNullText]"
              :value="section15.regulation3"
              @change="updateRegulation3"
              name="regulation3"
              label="細則3"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              ><template v-slot:selection="{ item, index }">
                <v-chip
                  v-show="item"
                  :key="index"
                  :input-value="index === item"
                  :disabled="!isEditing"
                  :class="{ 'opacity-1': !isEditing }"
                  @click:close="deleteSelectedRegulation3(index)"
                >
                  {{ item }}
                  <v-icon small @click.stop="deleteSelectedRegulation3(index)"
                    >mdi-close</v-icon
                  >
                </v-chip>
              </template></v-combobox
            >
          </td>
        </tr>
        <tr v-if="section15.applicable && section15.regulation3">
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">細則4</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="[]"
              :rules="[hasNoNullText]"
              :value="section15.regulation4"
              @change="updateRegulation4"
              name="regulation4"
              label="細則4"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              ><template v-slot:selection="{ item, index }">
                <v-chip
                  v-show="item"
                  :key="index"
                  :input-value="index === item"
                  :disabled="!isEditing"
                  :class="{ 'opacity-1': !isEditing }"
                  @click:close="deleteSelectedRegulation4(index)"
                >
                  {{ item }}
                  <v-icon small @click.stop="deleteSelectedRegulation4(index)"
                    >mdi-close</v-icon
                  >
                </v-chip>
              </template></v-combobox
            >
          </td>
        </tr>
        <tr v-if="section15.applicable && section15.regulation4">
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">細則5</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="[]"
              :rules="[hasNoNullText]"
              :value="section15.regulation5"
              @change="updateRegulation5"
              name="regulation5"
              label="細則5"
              type="text"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
              chips
              ><template v-slot:selection="{ item, index }">
                <v-chip
                  v-show="item"
                  :key="index"
                  :input-value="index === item"
                  :disabled="!isEditing"
                  :class="{ 'opacity-1': !isEditing }"
                  @click:close="deleteSelectedRegulation5(index)"
                >
                  {{ item }}
                  <v-icon small @click.stop="deleteSelectedRegulation5(index)"
                    >mdi-close</v-icon
                  >
                </v-chip>
              </template></v-combobox
            >
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <v-dialog
      v-if="isEditing && deleteSection15MaterialModal"
      v-model="deleteSection15MaterialModal"
      width="500"
    >
      <template v-slot:activator="dialogActivator">
        <v-btn
          fab
          color="error"
          x-small
          @click="openDeleteSection15MaterialModal()"
          v-on="dialogActivator.on"
          v-bind="dialogActivator.attrs"
        >
          <v-icon> mdi-minus </v-icon>
        </v-btn>
      </template>

      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第15章の成分情報のデータを削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
          <p>削除するデータ</p>
          成分名及びCAS:
          {{
            `${
              section15.material_list[selectedMaterialIndex].material_name
            }(${section15.material_list[selectedMaterialIndex].cas_list
              .map((x) => x.cas_number)
              .join(',')})`
          }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteMaterial(selectedMaterialIndex),
                closeDeleteSection15MaterialModal()
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="gray" text @click="closeDeleteSection15MaterialModal()">
            キャンセル
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { PropType, computed, onMounted, onUpdated, ref } from 'vue';
import { uniqBy } from 'lodash';

import { FormItem } from '@/interfaces/lib/model';
import { section15List } from '@/lib/formItem';
import { hasNoNullText, hasNoNullTextArray, isNumberAndAlphabetsAndHyphenArray, required } from '@/lib/rule';

interface LawItem {
  text: string;
  value: string;
  children?: LawItem[];
}

type ComputedChildren = LawItem[] | [];

interface SdsSection15 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  law: string;
  regulation1: string;
  regulation2: string;
  regulation3: string;
  regulation4: string;
  regulation5: string;
  applicable: boolean;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
  material_list: Array<{
    id: number;
    sds_id: string;
    sds_section15_id: number;
    material_name: string;
    cas_list: Array<{
      id: number;
      sds_id: string;
      sds_section15_material_id: number;
      cas_number: string;
      created_at: string;
      updated_at: string;
      deleted_at: string | null;
    }>;
    created_at: string;
    updated_at: string;
    deleted_at: string | null;
  }>;
}

const props = defineProps({
  section15: {
    type: Object as PropType<SdsSection15>,
    required: true,
    default: () => {},
  },
  isEditing: {
    type: Boolean,
    default: false,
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
  (e: 'update:section15', data: SdsSection15): void;
  (e: 'update:materialFormItems', data: Array<FormItem>): void;
  (e: 'update:casFormItems', data: Array<FormItem>): void;
  (e: 'deleteData'): void;
}>();

const form = ref<any | null>(null);
const isValid = ref<boolean>(false);
const deleteSection15Modal = ref<boolean>(false);
const deleteSection15MaterialModal = ref<boolean>(false);
const selectedMaterialIndex = ref<number>(0);

const updateSelectedMaterialIndex = (index: number): void => {
  selectedMaterialIndex.value = index;
};

const convCasList = (casList: any, i: number): Array<FormItem | string> => {
  const list: Array<string> = casList.map((x) => {
    return x.cas_number;
  });
  return list;
};

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const extractJapaneseLawName = (text) => {
  const parts = text.split(';');
  if (parts.length <= 1) {
    return text;
  }
  return parts[0].trim() + ' ; ' + parts[1].trim();
};

const extractJapaneseRegulationName = (text) => {
  const parts = text.split(';');
  if (parts.length <= 1) {
    return text;
  }
  return parts[0].trim();
};

const deleteSelectedLaw = (index) => {
  const data = { ...props.section15 };
  data.law = '';
  data.regulation1 = '';
  data.regulation2 = '';
  data.regulation3 = '';
  data.regulation4 = '';
  data.regulation5 = '';
  emits('update:section15', data);
};

const updateLaw = (e: null | string | FormItem) => {
  const data = { ...props.section15 };

  if (e == null) {
    data.law = '';
  } else if (typeof e == 'string') {
    data.law = e;
  } else if (e?.text) {
    data.law = e.text;
  } else {
    data.law = '';
  }

  emits('update:section15', data);
};

const deleteSelectedRegulation1 = (index) => {
  const data = { ...props.section15 };
  data.regulation1 = '';
  data.regulation2 = '';
  data.regulation3 = '';
  data.regulation4 = '';
  data.regulation5 = '';
  emits('update:section15', data);
};

const deleteSelectedRegulation2 = (index) => {
  const data = { ...props.section15 };
  data.regulation2 = '';
  data.regulation3 = '';
  data.regulation4 = '';
  data.regulation5 = '';
  emits('update:section15', data);
};

const deleteSelectedRegulation3 = (index) => {
  const data = { ...props.section15 };
  data.regulation3 = '';
  data.regulation4 = '';
  data.regulation5 = '';
  emits('update:section15', data);
};

const deleteSelectedRegulation4 = (index) => {
  const data = { ...props.section15 };
  data.regulation4 = '';
  data.regulation5 = '';
  emits('update:section15', data);
};

const deleteSelectedRegulation5 = (index) => {
  const data = { ...props.section15 };
  data.regulation5 = '';
  emits('update:section15', data);
};

const updateRegulation1 = (e: null | string | FormItem) => {
  const data = { ...props.section15 };

  if (e == null) {
    data.regulation1 = '';
  } else if (typeof e == 'string') {
    data.regulation1 = e;
  } else if (e?.text) {
    data.regulation1 = e.text;
  } else {
    data.regulation1 = '';
  }

  emits('update:section15', data);
};

const updateRegulation2 = (e: null | string | FormItem) => {
  const data = { ...props.section15 };

  if (e == null) {
    data.regulation2 = '';
  } else if (typeof e == 'string') {
    data.regulation2 = e;
  } else if (e?.text) {
    data.regulation2 = e.text;
  } else {
    data.regulation2 = '';
  }

  emits('update:section15', data);
};

const updateRegulation3 = (e: null | string | FormItem) => {
  const data = { ...props.section15 };

  if (e == null) {
    data.regulation3 = '';
  } else if (typeof e == 'string') {
    data.regulation3 = e;
  } else if (e?.text) {
    data.regulation3 = e.text;
  } else {
    data.regulation3 = '';
  }

  emits('update:section15', data);
};

const updateRegulation4 = (e: null | string | FormItem) => {
  const data = { ...props.section15 };

  if (e == null) {
    data.regulation4 = '-';
  } else if (typeof e == 'string') {
    data.regulation4 = e;
  } else if (e?.text) {
    data.regulation4 = e.text;
  } else {
    data.regulation4 = '';
  }

  emits('update:section15', data);
};

const updateRegulation5 = (e: null | string | FormItem) => {
  const data = { ...props.section15 };

  if (e == null) {
    data.regulation5 = '-';
  } else if (typeof e == 'string') {
    data.regulation5 = e;
  } else if (e?.text) {
    data.regulation5 = e.text;
  } else {
    data.regulation5 = '';
  }

  emits('update:section15', data);
};

const updateMaterialName = (e: string | FormItem, i: number) => {
  const data = { ...props.section15 };

  if (typeof e == 'string') {
    data.material_list[i].material_name = e;
  } else if (e?.text) {
    data.material_list[i].material_name = e.text;
  } else {
    data.material_list[i].material_name = '';
  }

  emits('update:section15', data);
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

const updateCasNumber = (e: Array<string | FormItem>, i: number) => {
  const data = { ...props.section15 };
  data.material_list[i].cas_list = [];

  for (const cas of e) {
    if (typeof cas == 'string') {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section15_material_id: data.material_list[i].id,
        cas_number: cas,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    } else if (cas?.text) {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section15_material_id: data.material_list[i].id,
        cas_number: cas.text,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    } else {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section15_material_id: data.material_list[i].id,
        cas_number: cas.text,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    }
  }

  emits('update:section15', data);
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

const addMaterial = (): void => {
  const data = { ...props.section15 };

  data.material_list.push({
    id: 0,
    sds_id: props.section15.sds_id,
    sds_section15_id: props.section15.id,
    material_name: '',
    cas_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });

  emits('update:section15', data);
};

const deleteMaterial = (materialIndex: number): void => {
  const data = { ...props.section15 };

  const deleted_at = DateTime.local().toString();
  data.material_list[materialIndex].deleted_at = deleted_at;
  for (let j = 0; j < data.material_list[materialIndex].cas_list.length; j++) {
    data.material_list[materialIndex].cas_list[j].deleted_at = deleted_at;
  }

  emits('update:section15', data);
};

const deleteData = (): void => {
  const data = { ...props.section15 };

  const deleted_at = DateTime.local().toString();
  data.deleted_at = deleted_at;
  for (let i = 0; i < data.material_list.length; i++) {
    data.material_list[i].deleted_at = deleted_at;
    for (let j = 0; j < data.material_list[i].cas_list.length; j++) {
      data.material_list[i].cas_list[j].deleted_at = deleted_at;
    }
  }

  emits('update:section15', data);
};

const findSelected = (list: LawItem[], value: string): ComputedChildren => {
  const selected = list.find((item) => item.value === value);
  return selected && selected.children ? selected.children : [];
};

const selectedLawChildren = computed<ComputedChildren>(() => {
  return findSelected(section15List, props.section15.law);
});

const selectedRegulation1Children = computed<ComputedChildren>(() => {
  return findSelected(selectedLawChildren.value, props.section15.regulation1);
});
const openDeleteSection15Modal = (): void => {
  deleteSection15Modal.value = true;
};
const closeDeleteSection15Modal = (): void => {
  deleteSection15Modal.value = false;
};
const openDeleteSection15MaterialModal = (): void => {
  deleteSection15MaterialModal.value = true;
};
const closeDeleteSection15MaterialModal = (): void => {
  deleteSection15MaterialModal.value = false;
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
