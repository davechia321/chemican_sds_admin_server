<template>
  <div>
    <v-simple-table>
      <template v-slot:default>
        <thead>
          <tr>
            <th style="width: 13%;">構成</th>
            <th style="width: 13%;" v-if="section3.material_list.length">化学物質名</th>
            <th style="width: 13%;" v-if="section3.material_list.length">CAS番号</th>
            <th style="width: 13%;" v-if="section3.material_list.length">化審法番号</th>
            <th style="width: 13%;" v-if="section3.material_list.length">安衛法番号</th>
            <th style="width: 13%;" v-if="section3.material_list.length">含有割合・含有量・濃度</th>
            <th style="width: 13%;" v-if="section3.material_list.length">単位</th>
            <th style="width: 9%;" v-if="section3.material_list.length && isEditing"></th>
          </tr>
        </thead>
        <tbody>
          <tr
            v-if="!section3.material_list.length"
            data-cy="sds_table_section1_admin_section3__data-table__section3"
          >
            <td
              data-cy="sds_table_section1_admin_section3__data-table__section3-composition"
            >
              {{ section3.composition }}
            </td>
          </tr>
          <tr
            v-else
            v-for="(material, index) in section3.material_list"
            data-cy="sds_table_section1_admin_section3__data-table__section3"
          >
            <td
              v-if="index==0"
              :rowspan="section3.material_list.length"
              data-cy="sds_table_section1_admin_section3__data-table__section3-composition"
            >
              {{ section3.composition }}
            </td>
            <td
              :style="{
                textDecoration: material.deleted_at ? 'line-through' : 'none',
              }"
              data-cy="sds_table_section1_admin_section3__data-table__section3-material-name"
            >
              {{ material.material_name }}
            </td>
            <td
              :style="{
                textDecoration: material.deleted_at ? 'line-through' : 'none',
              }"
              data-cy="sds_table_section1_admin_section3__data-table__section3-cas-name"
            >
              {{
                material.cas_list
                  .map((x) => x.cas_number)
                  .join(', ')
              }}
            </td>
            <td
              :style="{
                textDecoration: material.deleted_at ? 'line-through' : 'none',
              }"
              data-cy="sds_table_section1_admin_section3__data-table__section3-material-encs-number"
            >
              {{ material.encs_number.replace("|", ", ") }}
            </td>
            <td
              :style="{
                textDecoration: material.deleted_at ? 'line-through' : 'none',
              }"
              data-cy="sds_table_section1_admin_section3__data-table__section3-material-ishl-number"
            >
              {{ material.ishl_number.replace("|", ", ") }}
            </td>
            <td
              :style="{
                textDecoration: material.deleted_at ? 'line-through' : 'none',
              }"
              data-cy="sds_table_section1_admin_section3__data-table__section3-material-concentration"
            >
              <div
                v-if="
                  material.concentration_min == null && material.concentration_max == null
                "
              >
                非公開
              </div>
              <div
                v-else-if="
                  material.concentration_inequarity_sign_min === '='
                "
              >
                {{ material.concentration_min }}
                {{ material.concentration_unit }}
                と等しい
              </div>
              <div v-else>
                {{ material.concentration_min }}
                {{ material.concentration_unit }}
                {{
                  formatInequality(
                    material.concentration_inequarity_sign_min
                  )
                }}
                {{ material.concentration_max }}
                {{ material.concentration_unit }}
                {{
                  formatInequality(
                    material.concentration_inequarity_sign_max
                  )
                }}
              </div>
            </td>
            <td
              :style="{
                textDecoration: material.deleted_at ? 'line-through' : 'none',
              }"
              data-cy="sds_table_section1_admin_section3__data-table__section3-material-concentration-unit"
            >
              {{ material.concentration_unit }}
            </td>
            <td v-if="isEditing">
              <v-btn
                @click="
                  section3Index = index;
                  openEditSection3Modal();
                  bindUpdatedMaterial(material);
                  bindMaterialInequality(material);
                "
                :disabled="!isEditing || !!material.deleted_at"
                x-small
                fab
                depressed
                color="primary"
                class="mr-2"
              >
                <v-icon>mdi-pencil</v-icon>
              </v-btn>
              <v-btn
                v-if="!!material.deleted_at"
                @click="
                  openRescueSection3Modal();
                  section3Index = index;
                "
                :disabled="!isEditing"
                x-small
                fab
                depressed
                color="primary"
              >
                <v-icon>mdi-delete-clock-outline</v-icon>
              </v-btn>
              <v-btn
                v-else
                @click="
                  openDeleteSection3Modal();
                  section3Index = index;
                "
                :disabled="!isEditing"
                x-small
                fab
                depressed
                color="error"
              >
                <v-icon>mdi-minus</v-icon>
              </v-btn>
            </td>
          </tr>
        </tbody>
      </template>
    </v-simple-table>
    <v-dialog v-if="isEditing && modalDeleteSection3" v-model="modalDeleteSection3" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          本当に削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text class="mt-5">
          「削除する」をクリックすると、選択されたデータに削除フラグを付与します。<br />
          成分名: {{ section3.material_list[section3Index].material_name }}
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSection3();
              closeDeleteSection3Modal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteSection3Modal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing && modalRescueSection3" v-model="modalRescueSection3" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          削除フラグを取り消しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text class="mt-5">
          「削除フラグを取り消す」をクリックすると、選択されたデータに削除フラグを付与します。<br />
          成分名: {{ section3.material_list[section3Index].material_name }}
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection3Modal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueSection3();
              closeRescueSection3Modal();
            "
          >
            削除フラグを取り消す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing && modalEditSection3" v-model="modalEditSection3" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <v-form class="flex-table-container" v-model="isValidUpdateForm">
            <v-container class="px-5 mt-5">
              <v-row>
                <v-col cols="12">
                  <v-text-field
                    :readonly="!isEditing"
                    :rules="[required]"
                    :value="updatedMaterial.material_name"
                    @input="updateMaterialName($event)"
                    label="化学物質名 / Chemical Name"
                    outlined
                    class="sds-input"
                  ></v-text-field>
                  <v-combobox
                    :readonly="!isEditing"
                    :value="bindCas(updatedMaterial.cas_list)"
                    :rules="[isNumberAndAlphabetsAndHyphenArray]"
                    :items="textFormList"
                    :disabled="!updatedMaterial.material_name"
                    @change="updateCas($event)"
                    item-text="text"
                    item-value="value"
                    class="sds-input"
                    label="CAS番号 / CAS Number・CAS RN"
                    outlined
                    multiple
                    chips
                    small-chips
                    deletable-chips
                  />
                  <v-combobox
                    :readonly="!isEditing"
                    :rules="[requiredSelection]"
                    :items="textFormList"
                    :value="encsNumberValue(updatedMaterial.encs_number)"
                    @change="updateEncsNumber($event)"
                    item-text="text"
                    item-value="value"
                    outlined
                    multiple
                    chips
                    small-chips
                    deletable-chips
                    label="官報公示番号・官報公示番号（化審法）・化審法番号 / ENCS Number・CSCL Number"
                    class="sds-input"
                  />
                  <v-combobox
                    :readonly="!isEditing"
                    :rules="[requiredSelection]"
                    :items="textFormList"
                    :value="ishlNumberValue(updatedMaterial.ishl_number)"
                    @change="updateIshlNumber($event)"
                    item-text="text"
                    item-value="value"
                    outlined
                    multiple
                    chips
                    small-chips
                    deletable-chips
                    label="官報公示番号（安衛法番号）・安衛法番号 / ISHL Number・ISHA Number"
                    class="sds-input"
                  />

                  <v-checkbox
                    v-model="isMaterialConcentrationSecret"
                    label="含有量が非公開または不明の場合はチェック"
                    color="primary"
                  />
                  <template v-if="!isMaterialConcentrationSecret">
                    <v-select
                      :readonly="!isEditing"
                      :rules="[required]"
                      :items="concentrationInequarityList"
                      v-model="concentrationInequarity"
                      @input="updateMaterialConcentrationInequarity"
                      name="concentrationInequarity"
                      label="重量%・含有割合・含有量・濃度 / Concentration・Content %"
                      outlined
                      class="sds-input"
                    />

                    <template v-if="concentrationInequarity !== 0">
                      <div class="flex-container">
                        <div class="text-field-wrapper">
                          <template>
                            <v-text-field
                              v-if="showInequalityMin(concentrationInequarity)"
                              :readonly="!isEditing"
                              :rules="[isFloat]"
                              :value="updatedMaterial.concentration_min"
                              @input="updateConcentrationMin($event)"
                              outlined
                              type="number"
                              class="input-border-bottom mr-1"
                              width="100px"
                              :label="concentrationInequarity == 1 ? '値' : '最小値'"
                              :suffix="updatedMaterial.concentration_unit + ' ' + inequalityMin(concentrationInequarity)"
                            ></v-text-field>
                            <v-text-field
                              v-if="showInequalityMax(concentrationInequarity)"
                              :readonly="!isEditing"
                              :rules="[isFloat]"
                              :value="updatedMaterial.concentration_max"
                              @input="updateConcentrationMax($event)"
                              outlined
                              type="number"
                              class="input-border-bottom mx-1"
                              width="100px"
                              label="最大値"
                              :suffix="updatedMaterial.concentration_unit + ' ' + inequalityMax(concentrationInequarity)"
                            ></v-text-field>
                          </template>
                          <v-combobox
                            :readonly="!isEditing"
                            :items="concentrationUnitList"
                            :rules="[required]"
                            :value="updatedMaterial.concentration_unit"
                            @input="updateConcentrationUnit($event)"
                            label="単位"
                            outlined
                            class="ml-1"
                            width="100px"
                          />
                        </div>
                      </div>
                    </template>
                  </template>
                </v-col>
                <v-col aria-controls="2" class="add-button-position">
                  <v-btn
                    :disabled="!isValidUpdateForm"
                    @click="
                      updateMaterial(updatedMaterial, section3Index);
                      closeEditSection3Modal();
                    "
                    color="primary"
                    height="56"
                  >
                    変更する
                  </v-btn>
                </v-col>
              </v-row>
            </v-container>
          </v-form>
        </template>
        <v-card-actions>
          <v-btn
            color="cancel"
            text
            @click="closeEditSection3Modal"
          >
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { cloneDeep } from 'lodash';
import { DateTime } from 'luxon';
import { PropType, ref, reactive, computed, onMounted } from 'vue';

import { TEMPERATURE_MINIMUM, TEMPERATURE_MAXIMUM } from '@/lib/constant';
import { FormItem } from '@/interfaces/lib/model';
import { formatInequality } from '@/lib/formatter';
import { SdsSection3, SdsSection3Material, SdsSection3Cas } from '@/interfaces/model/admin/sds';
import { NewSdsSection3Material } from '@/lib/constructor/model/admin/sds';
import {
  textFormList,
  compositionList,
  concentrationInequarityList,
  concentrationInequaritySignMinList,
  concentrationInequaritySignMaxList,
  concentrationUnitList,
} from '@/lib/formItem';
import {
  isNumberAndAlphabetsAndHyphenArray,
  required,
  isFloat,
  requiredSelection,
} from '@/lib/rule';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  section3: {
    type: Object as PropType<SdsSection3>,
  },
  productIndex: {
    type: Number,
    default: 0,
  },
  products: {
    type: Array as PropType<Array<SdsProduct>>,
    default: () => [],
  },
});

const isNewMaterialConcentrationSecret = ref<boolean>(false);
const isMaterialConcentrationSecret = ref<boolean>(false);
const isValid = ref<boolean>(false);
const isValidUpdateForm = ref<boolean>(false);
const form = ref<any | null>(null);
const expanded = ref<Array<boolean>>([0]);
const concentrationInequarity = ref<number>(1);
const newMaterialConcentrationInequarity = ref<number>(1);
const manufacturerIndex = ref<number>(0);
const section3Index = ref<number>(0);
const modalRescueSection3 = ref<boolean>(false);
const modalDeleteSection3 = ref<boolean>(false);
const modalEditSection3 = ref<boolean>(false);
const newMaterial = reactive<SdsSection3Material>({
  ...cloneDeep(NewSdsSection3Material),
  sds_id: props.section3.sds_id,
  sds_section3_id: props.section3.id,
  concentration_unit: '%',
});
const updatedMaterial = reactive<SdsSection3Material>({...NewSdsSection3Material});

const openDeleteSection3Modal = (): void => {
  modalDeleteSection3.value = true;
};

const closeDeleteSection3Modal = (): void => {
  modalDeleteSection3.value = false;
};

const openRescueSection3Modal = (): void => {
  modalRescueSection3.value = true;
};

const closeRescueSection3Modal = (): void => {
  modalRescueSection3.value = false;
};

const openEditSection3Modal = (): void => {
  modalEditSection3.value = true;
};

const closeEditSection3Modal = (): void => {
  modalEditSection3.value = false;
};

const emits = defineEmits<{
  (e: 'update:section3', data: SdsSection3): void;
  (e: 'update:products', data: Array<SdsProduct>): void;
}>();

const clearNewMaterialForm = () => {
  newMaterialConcentrationInequarity.value = 1;

  newMaterial.material_name = '';
  newMaterial.concentration_inequarity_sign_min = '≦';
  newMaterial.concentration_inequarity_sign_max = '≦';
  newMaterial.concentration_min = 0;
  newMaterial.concentration_max = 0;
  newMaterial.concentration_unit = '%';
  newMaterial.encs_number = '';
  newMaterial.ishl_number = '';
  newMaterial.cas_list = [];
};

const bindUpdatedMaterial = (material: SdsSection3Material): void => {
  updatedMaterial.id = material.id;
  updatedMaterial.sds_id = material.sds_id;
  updatedMaterial.sds_section3_id = material.sds_section3_id;
  updatedMaterial.material_name = material.material_name;
  updatedMaterial.concentration = material.concentration;
  updatedMaterial.concentration_inequarity_sign_min = material.concentration_inequarity_sign_min;
  updatedMaterial.concentration_inequarity_sign_max = material.concentration_inequarity_sign_max;
  updatedMaterial.concentration_min = material.concentration_min;
  updatedMaterial.concentration_max = material.concentration_max;
  updatedMaterial.concentration_unit = material.concentration_unit;
  updatedMaterial.encs_number = material.encs_number;
  updatedMaterial.ishl_number = material.ishl_number;
  updatedMaterial.cas_list = material.cas_list;
  updatedMaterial.deleted_at = material.deleted_at;

  isMaterialConcentrationSecret.value = material.concentration_min == null && material.concentration_max == null;
};

const bindCas = (casList: Array<SdsSection3Cas>): Array<string> => {
  return casList.map((x: SdsSection3Cas) => {
    return x.cas_number;
  });
};

const bindMaterialInequality = (material: SdsSection3Material) => {
  switch (material.concentration_inequarity_sign_min) {
    case '=':
      concentrationInequarity.value = 1;
      break;
    case '≧':
      switch (material.concentration_inequarity_sign_max) {
        case '≦':
          concentrationInequarity.value = 6;
          break;
        case '<':
          concentrationInequarity.value = 7;
          break;
        default:
          concentrationInequarity.value = 1;
          break;
      }
      break;
    case '>':
      switch (material.concentration_inequarity_sign_max) {
        case '≦':
          concentrationInequarity.value = 8;
          break;
        case '<':
          concentrationInequarity.value = 9;
          break;
        default:
          concentrationInequarity.value = 1;
          break;
      }
      break;
    default:
      concentrationInequarity.value = 1;
      break;
  }
};

const showInequalityMin = (concentrationInequarityMin: number): boolean => {
  switch (concentrationInequarityMin) {
    case 1:
      return true;
    case 2:
      return true;
    case 3:
      return true;
    case 4:
      return false;
    case 5:
      return false;
    case 6:
      return true;
    case 7:
      return true;
    case 8:
      return true;
    case 9:
      return true;
    default:
      return false;
  }
};

const showInequalityMax = (concentrationInequarityMax: number): boolean => {
  switch (concentrationInequarityMax) {
    case 1:
      return false;
    case 2:
      return false;
    case 3:
      return false;
    case 4:
      return true;
    case 5:
      return true;
    case 6:
      return true;
    case 7:
      return true;
    case 8:
      return true;
    case 9:
      return true;
    default:
      return false;
  }
};

const inequalityMin = (inequarityMin: number): string => {
  switch (inequarityMin) {
    case 1:
      return 'と等しい';
    case 2:
      return '以上';
    case 3:
      return 'より大きい';
    case 4:
      return '';
    case 5:
      return '';
    case 6:
      return '以上';
    case 7:
      return '以上';
    case 8:
      return 'より大きい';
    case 9:
      return 'より大きい';
    default:
      return '';
  }
};

const inequalityMax = (inequarityMax: number): string => {
  switch (inequarityMax) {
    case 1:
      return '';
    case 2:
      return '';
    case 3:
      return '';
    case 4:
      return '以下';
    case 5:
      return '未満';
    case 6:
      return '以下';
    case 7:
      return '未満';
    case 8:
      return '以下';
    case 9:
      return '未満';
    default:
      return '';
  }
};

const encsNumberValue = (encsNumber: string): Array<string> => {
  return encsNumber.split('|').filter((x) => x != '');
};

const ishlNumberValue = (ishlNumber: string): Array<string> => {
  return ishlNumber.split('|').filter((x) => x != '');
};

const addSection3Material = (): void => {
  if (!isNewMaterialConcentrationSecret.value) { 
    switch (newMaterialConcentrationInequarity.value) {
      case 1:
        newMaterial.concentration_inequarity_sign_min = '=';
        newMaterial.concentration_inequarity_sign_max = '=';
        newMaterial.concentration_max = newMaterial.concentration_min;
        break
      case 2:
        newMaterial.concentration_inequarity_sign_min = '≧';
        newMaterial.concentration_inequarity_sign_max = '≦';
        newMaterial.concentration_max = 100;
        break
      case 3:
        newMaterial.concentration_inequarity_sign_min = '>';
        newMaterial.concentration_inequarity_sign_max = '≦';
        newMaterial.concentration_max = 100;
        break
      case 4:
        newMaterial.concentration_inequarity_sign_min = '≧';
        newMaterial.concentration_inequarity_sign_max = '≦';
        newMaterial.concentration_min = 0;
        break
      case 5:
        newMaterial.concentration_inequarity_sign_min = '≧';
        newMaterial.concentration_inequarity_sign_max = '<';
        newMaterial.concentration_min = 0;
        break
      case 6:
        newMaterial.concentration_inequarity_sign_min = '≧';
        newMaterial.concentration_inequarity_sign_max = '≦';
        break
      case 7:
        newMaterial.concentration_inequarity_sign_min = '≧';
        newMaterial.concentration_inequarity_sign_max = '<';
        break
      case 8:
        newMaterial.concentration_inequarity_sign_min = '>';
        newMaterial.concentration_inequarity_sign_max = '≦';
        break
      case 9:
        newMaterial.concentration_inequarity_sign_min = '>';
        newMaterial.concentration_inequarity_sign_max = '<';
        break
      default:
        newMaterial.concentration_inequarity_sign_min = '=';
        newMaterial.concentration_inequarity_sign_max = '=';
        break
    }
  } else {
    newMaterial.concentration_min = null;
    newMaterial.concentration_max = null;
    newMaterial.concentration_inequarity_sign_max = '=';
    newMaterial.concentration_inequarity_sign_min = '=';
    newMaterial.concentration_unit = '';
    newMaterial.concentration_note = '非公開';
  }
  const section3 = { ...cloneDeep(props.section3) };
  section3.material_list.push({...cloneDeep(newMaterial)});
  
  emits('update:section3', section3);
};

const updateComposition = (e: string): void => {
  const section3 = { ...props.section3 };
  section3.composition = e;

  emits('update:section3', section3);
};

const updateMaterialName = (e: string): void => {
  updatedMaterial.material_name = e;
};

const updateEncsNumber = (e: Array<string | FormItem>): void => {
  const encsList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });
  updatedMaterial.encs_number = encsList.join('|');
};

const updateIshlNumber = (e: Array<string | FormItem>): void => {
  const ishlList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });
  updatedMaterial.ishl_number = ishlList.join('|');
};

const updateConcentrationMin = (e: number): void => {
  updatedMaterial.concentration_min = e;
};

const updateConcentrationMax = (e: number): void => {
  updatedMaterial.concentration_max = e;
};

const updateConcentrationInequaritySignMin = (e: string): void => {
  updatedMaterial.concentration_inequarity_sign_min = e;
};

const updateConcentrationInequaritySignMax = (e: string): void => {
  updatedMaterial.concentration_inequarity_sign_max = e;
};

const updateConcentrationUnit = (e: null | string | FormItem): void => {
  updatedMaterial.concentration_unit = e?.value ?? e ?? '';
};

const updateCas = (e: Array<string | FormItem>, materialIndex: number) => {
  const casList: Array<SdsSection3Cas> = e.map((i: string | FormItem) => {
    return {
      id: 0,
      cas_number: i?.value ?? i,
      sds_id: updatedMaterial.sds_id,
      sds_section3_material_id: updatedMaterial.id,
      created_at: '',
      updated_at: '',
      deleted_at: null,
    };
  });
  updatedMaterial.cas_list = casList;
};

const updateNewMaterialConcentrationInequarity = (e: number | null): void => {
  const inequarity: number = e ?? 1;
  switch (inequarity) {
    case 1:
      newMaterial.concentration_inequarity_sign_min = '=';
      newMaterial.concentration_inequarity_sign_max = '=';
      newMaterial.concentration_max = newMaterial.concentration_min;
      break
    case 2:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_max = 100;
      break
    case 3:
      newMaterial.concentration_inequarity_sign_min = '>';
      newMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_max = 100;
      break
    case 4:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_min = 0;
      break
    case 5:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '<';
      newMaterial.concentration_min = 0;
      break
    case 6:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '≦';
      break
    case 7:
      newMaterial.concentration_inequarity_sign_min = '≧';
      newMaterial.concentration_inequarity_sign_max = '<';
      break
    case 8:
      newMaterial.concentration_inequarity_sign_min = '>';
      newMaterial.concentration_inequarity_sign_max = '≦';
      break
    case 9:
      newMaterial.concentration_inequarity_sign_min = '>';
      newMaterial.concentration_inequarity_sign_max = '<';
      break
    default:
      newMaterial.concentration_inequarity_sign_min = '=';
      newMaterial.concentration_inequarity_sign_max = '=';
      break
  }
};

const updateMaterialConcentrationInequarity = (e: number | null): void => {
  const inequarity: number = e ?? 1;
  switch (inequarity) {
    case 1:
      updatedMaterial.concentration_inequarity_sign_min = '=';
      updatedMaterial.concentration_inequarity_sign_max = '=';
      newMaterial.concentration_max = newMaterial.concentration_min;
      break
    case 2:
      updatedMaterial.concentration_inequarity_sign_min = '≧';
      updatedMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_max = 100;
      break
    case 3:
      updatedMaterial.concentration_inequarity_sign_min = '>';
      updatedMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_max = 100;
      break
    case 4:
      updatedMaterial.concentration_inequarity_sign_min = '≧';
      updatedMaterial.concentration_inequarity_sign_max = '≦';
      newMaterial.concentration_min = 0;
      break
    case 5:
      updatedMaterial.concentration_inequarity_sign_min = '≧';
      updatedMaterial.concentration_inequarity_sign_max = '<';
      newMaterial.concentration_min = 0;
      break
    case 6:
      updatedMaterial.concentration_inequarity_sign_min = '≧';
      updatedMaterial.concentration_inequarity_sign_max = '≦';
      break
    case 7:
      updatedMaterial.concentration_inequarity_sign_min = '≧';
      updatedMaterial.concentration_inequarity_sign_max = '<';
      break
    case 8:
      updatedMaterial.concentration_inequarity_sign_min = '>';
      updatedMaterial.concentration_inequarity_sign_max = '≦';
      break
    case 9:
      updatedMaterial.concentration_inequarity_sign_min = '>';
      updatedMaterial.concentration_inequarity_sign_max = '<';
      break
    default:
      updatedMaterial.concentration_inequarity_sign_min = '=';
      updatedMaterial.concentration_inequarity_sign_max = '=';
      break
  }
};

const updateNewMaterialName = (e: string | null): void => {
  newMaterial.material_name = e ?? '';
};

const updateNewMaterialEncsNumber = (e: Array<string | FormItem>): void => {
  const encsList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });
  newMaterial.encs_number = encsList.join('|');
};

const updateNewMaterialIshlNumber = (e: Array<string | FormItem>): void => {
  const ishlList = e.map((item) => {
    if (typeof item == 'string') {
      return item;
    } else {
      return String(item.value);
    }
  });
  newMaterial.ishl_number = ishlList.join('|');
};

const updateNewMaterialCas = (e: Array<string | FormItem>) => {
  const casList: Array<SdsSection3Cas> = e.map((i: string | FormItem) => {
    return {
      id: 0,
      sds_id: props.section3.sds_id,
      sds_section3_material_id: 0,
      cas_number: i?.value ?? i,
      created_at: '',
      updated_at: '',
      deleted_at: null,
    };
  });
  newMaterial.cas_list = casList;
};

const updateNewMaterialConcentrationMin = (e: number | null): void => {
  newMaterial.concentration_min = Number(e) ?? 0;
};

const updateNewMaterialConcentrationMax = (e: number | null): void => {
  newMaterial.concentration_max = Number(e) ?? 0;
};

const updateNewMaterialConcentrationUnit = (
  e: null | string | FormItem,
): void => {
  if (typeof e == 'string') {
    newMaterial.concentration_unit = e;
  } else if (e?.text) {
    newMaterial.concentration_unit = e.text;
  } else {
    newMaterial.concentration_unit = '';
  }
};

const updateMaterial = (material: SdsSection3Material, index: number): void => {
  const section3 = { ...props.section3 };
  section3.material_list[index].id = material.id;
  section3.material_list[index].sds_id = material.sds_id;
  section3.material_list[index].sds_section3_id = material.sds_section3_id;
  section3.material_list[index].material_name = material.material_name;
  section3.material_list[index].concentration = material.concentration;
  section3.material_list[index].concentration_inequarity_sign_min = material.concentration_inequarity_sign_min;
  section3.material_list[index].concentration_inequarity_sign_max = material.concentration_inequarity_sign_max;
  section3.material_list[index].concentration_min = material.concentration_min;
  section3.material_list[index].concentration_max = material.concentration_max;
  section3.material_list[index].concentration_unit = material.concentration_unit;
  section3.material_list[index].encs_number = material.encs_number;
  section3.material_list[index].ishl_number = material.ishl_number;
  section3.material_list[index].cas_list = material.cas_list;
  section3.material_list[index].deleted_at = material.deleted_at;

  emits('update:section3', section3);
};

const rescueSection3 = (): void => {
  const data = props.section3;
  data.material_list[section3Index.value].deleted_at = null;
  for (const cas of data.material_list[section3Index.value].cas_list) {
    cas.deleted_at = null;
  }

  emits('update:section3', data);
};

const deleteSection3 = (): void => {
  const data = props.section3;
  data.material_list[section3Index.value].deleted_at = DateTime.utc().toString();
  for (const cas of data.material_list[section3Index.value].cas_list) {
    cas.deleted_at = DateTime.utc().toString();
  }

  emits('update:section3', data);
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
