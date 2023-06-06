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
    >
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">関連する成分及びCAS番号</td>
          <td>
            <v-row v-for="(material, i) in section15.material_list">
              <v-col
                cols="1"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn fab color="error" x-small @click="deleteMaterial(i)">
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="materialFormItems"
                  :value="material.material_name"
                  :rules="[required]"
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
                  :rules="[isNumberAndAlphabetsAndHyphenArray]"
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
            <v-btn fab color="error" x-small @click="deleteData">
              <v-icon> mdi-minus </v-icon>
            </v-btn>
          </td>
          <td class="content-item-title col-4">法令</td>
          <td>
            <v-combobox
              :readonly="!isEditing"
              :items="section15List"
              :value="section15.law"
              :rules="[required]"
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
              :rules="[]"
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
  </v-form>
</template>

<script setup lang="ts">
import { PropType, computed, onMounted, onUpdated, ref } from 'vue';
import { uniqBy } from 'lodash';

import { FormItem } from '@/interfaces/lib/model';
import { section15List } from '@/lib/formItem';
import { isNumberAndAlphabetsAndHyphenArray, required } from '@/lib/rule';

interface LawItem {
  text: string;
  value: string;
  children?: LawItem[];
}

type ComputedChildren = LawItem[] | [];

interface SdsSection15 {
  id: number;
  sds_id: string;
  sds_product_id: string;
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
    sds_section15_id: string;
    material_name: string;
    cas_list: Array<{
      id: number;
      sds_id: string;
      sds_section15_material_id: string;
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

const updateApplicable = (e: null | boolean) => {
  const data = { ...props.section15 };
  console.log(e);
  if (e == null) {
    data.applicable = false;
  } else {
    data.applicable = e;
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
        sds_section15_material_id: '',
        cas_number: cas,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    } else if (cas?.text) {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section15_material_id: '',
        cas_number: cas.text,
        created_at: '',
        updated_at: '',
        deleted_at: null,
      });
    } else {
      data.material_list[i].cas_list.push({
        id: 0,
        sds_id: '',
        sds_section15_material_id: '',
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
    sds_id: '',
    sds_section15_id: '',
    material_name: '',
    cas_list: [],
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });

  emits('update:section15', data);
};

const deleteMaterial = (i: number): void => {
  const data = { ...props.section15 };

  data.material_list.splice(i, 1);

  emits('update:section15', data);
};

const deleteData = (): void => {
  emits('deleteData');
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
