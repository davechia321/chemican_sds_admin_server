<template>
  <v-form class="sds-table-section1 flex-table-container">
    <template v-if="isEditing">
      <v-form
        v-model="isValid"
        @input="updateIsValid"
        ref="form"
      >
        <v-container class="px-5">
          <v-row>
            <v-col cols="12">
              <template>
                <v-combobox
                  :readonly="!isEditing"
                  v-model="newSection15MaterialName"
                  :items="materialFormItems"
                  :rules="[hasNoNullText]"
                  @change="setNewCas"
                  label="化学物質名 / Chemical Name"
                  outlined
                  class="sds-input"
                />
                <v-combobox
                  :readonly="!isEditing"
                  :value="newSection15Cas"
                  :items="casFormItems"
                  :rules="[hasNoNullTextArray, isNumberAndAlphabetsAndHyphenArray]"
                  :disabled="!newSection15MaterialName"
                  @change="updateNewSection15Cas"
                  label="CAS番号 / CAS Number・CAS RN"
                  outlined
                  multiple
                  chips
                  small-chips
                  deletable-chips
                  class="sds-input"
                />
                <v-select
                  :readonly="!isEditing"
                  v-model="newSection15.applicable"
                  :items="section15TypeList"
                  label="Type"
                  outlined
                  class="sds-input"
                ></v-select>
                <v-combobox
                  :readonly="!isEditing"
                  :items="section15List"
                  :value="newSection15LawList"
                  :rules=[requiredSelection]
                  @change="updateNewSection15LawList"
                  name="law"
                  label="法令"
                  type="text"
                  hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                  chips
                  outlined
                  multiple
                  deletable-chips
                  class="sds-input"
                ></v-combobox>
              </template>
            </v-col>
            <v-col class="add-button-position" aria-controls="2">
              <v-btn
                :disabled="!isValid"
                @click="addSection15(), clearNewSection15Form()"
                color="primary"
                height="56"
              >
                以上の適用法令を登録する
              </v-btn>
            </v-col>
          </v-row>
        </v-container>
      </v-form>
    </template>
    <v-divider></v-divider>
    <template>
      <v-expansion-panels readonly multiple flat v-model="expanded">
        <v-expansion-panel>
          <v-expansion-panel-header>
            <span class="font-weight-bold"
              >{{ products[productIndex]?.name }}が該当する法令</span
            ></v-expansion-panel-header
          >
          <v-divider></v-divider>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-simple-table>
                <template v-slot:default>
                  <thead>
                    <tr>
                      <th style="width: 30%;">成分名</th>
                      <th style="width: 30%;">CAS</th>
                      <th style="width: 30%;">該当する法令</th>
                      <th style="width: 10%;" v-if="isEditing"></th>
                    </tr>
                  </thead>
                  <tbody
                    v-for="(s15, index) in section15"
                    :key="index"
                  >
                    <tr
                      :style="{
                        textDecoration: s15.deleted_at
                          ? 'line-through'
                          : 'none',
                      }"
                      v-show="s15.applicable"
                    >
                      <td>
                        {{
                          s15.material_list
                            .map((item) => item.material_name)
                            .join(', ')
                        }}
                      </td>
                      <td>
                        {{
                          s15.material_list
                            .map((item) =>
                              item.cas_list
                                .map((cas) => cas.cas_number)
                                .join(', ')
                            )
                            .join(', ')
                        }}
                      </td>
                      <td>
                        <div v-if="s15.law">
                          {{ extractJapaneseLawName(s15.law) }}
                        </div>
                      </td>
                      <td v-if="isEditing">
                        <v-btn
                          @click="
                            openEditSection15Modal();
                            section15Index = index;
                            parseSection15(s15);
                          "
                          :disabled="!isEditing || !!s15.deleted_at"
                          x-small
                          fab
                          depressed
                          color="primary"
                          class="mr-2"
                        >
                          <v-icon>mdi-pencil</v-icon>
                        </v-btn>
                        <v-btn
                          v-if="!s15.deleted_at"
                          @click="
                            openDeleteSection15Modal();
                            section15Index = index;
                          "
                          :disabled="!isEditing || !!s15.deleted_at"
                          x-small
                          fab
                          depressed
                          color="error"
                        >
                          <v-icon>mdi-minus</v-icon>
                        </v-btn>
                        <v-btn
                          v-else
                          :disabled="!isEditing || !s15.deleted_at"
                          @click="
                            section15Index = index;
                            openRescueSection15Modal();
                          "
                          x-small
                          fab
                          depressed
                          color="primary"
                        >
                          <v-icon>mdi-delete-clock-outline</v-icon>
                        </v-btn>
                      </td>
                    </tr>
                  </tbody>
                </template>
              </v-simple-table>
            </div>
          </v-expansion-panel-content>
        </v-expansion-panel>
      </v-expansion-panels>
    </template>
    <template>
      <v-expansion-panels readonly multiple flat v-model="expanded">
        <v-expansion-panel>
          <v-expansion-panel-header>
            <span class="font-weight-bold"
              >{{ products[productIndex]?.name }}が<span
                style="color: red; flex: initial"
                >非該当</span
              >する法令</span
            >
          </v-expansion-panel-header>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-simple-table>
                <template v-slot:default>
                  <thead>
                    <tr>
                      <th style="width: 30%;">成分名</th>
                      <th style="width: 30%;">CAS</th>
                      <th style="width: 30%;">該当しない（非該当）法令</th>
                      <th style="width: 10%;" v-if="isEditing"></th>
                    </tr>
                  </thead>
                  <tbody>
                    <template
                      v-for="(s15, index) in section15"
                    >
                      <tr
                        :style="{
                          textDecoration: s15.deleted_at
                            ? 'line-through'
                            : 'none',
                        }"
                        v-show="!s15.applicable"
                      >
                        <td>
                          {{
                            s15.material_list
                              .map((material) => material.material_name)
                              .join(', ')
                          }}
                        </td>
                        <td>
                          {{
                            s15.material_list
                              .map((item) =>
                                item.cas_list
                                  .map((cas) => cas.cas_number)
                                  .join(', ')
                              )
                              .join(', ')
                          }}
                        </td>
                        <td>
                          <div v-if="s15.law">
                            {{ extractJapaneseLawName(s15.law) }}
                          </div>
                        </td>
                        <td v-if="isEditing">
                          <v-btn
                            @click="
                              openEditSection15Modal();
                              section15Index = index;
                              parseSection15(s15);
                            "
                            :disabled="!isEditing || !!s15.deleted_at"
                            x-small
                            fab
                            depressed
                            color="primary"
                            class="mr-2"
                          >
                            <v-icon>mdi-pencil</v-icon>
                          </v-btn>
                          <v-btn
                            v-if="!s15.deleted_at"
                            :disabled="!isEditing || !!s15.deleted_at"
                            @click="
                              openDeleteSection15Modal();
                              section15Index = index;
                            "
                            x-small
                            fab
                            depressed
                            color="error"
                          >
                            <v-icon>mdi-minus</v-icon>
                          </v-btn>
                          <v-btn
                            v-else
                            :disabled="!isEditing || !s15.deleted_at"
                            @click="
                              section15Index = index;
                              openRescueSection15Modal();
                            "
                            x-small
                            fab
                            depressed
                            color="primary"
                          >
                            <v-icon>mdi-delete-clock-outline</v-icon>
                          </v-btn>
                        </td>
                      </tr>
                    </template>
                  </tbody>
                </template>
              </v-simple-table>
            </div>
          </v-expansion-panel-content>
        </v-expansion-panel>
      </v-expansion-panels>
    </template>
    <v-dialog
      v-if="isEditing && modalDeleteSection15"
      v-model="modalDeleteSection15"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第15章のデータを削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データに削除フラグが付与されます。<br />
          付与された削除フラグは、画面上部の「保存」をクリックすることでデータベースに反映されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSection15Data();
              closeDeleteSection15Modal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteSection15Modal()">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog
      v-if="isEditing && modalRescueSection15"
      v-model="modalRescueSection15"
      width="500"
    >
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第15章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection15Modal()">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueSection15Data();
              closeRescueSection15Modal();
            "
          >
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditSection15" width="800">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          編集を行なってください
        </v-card-title>

        <v-divider></v-divider>
        <template v-if="isEditing">
          <v-form class="flex-table-container">
            <v-container class="px-5 mt-5">
              <v-row>
                <v-col cols="12">
                  <template>
                    <v-combobox
                      :readonly="!isEditing"
                      v-model="updatedSection15MaterialName"
                      :items="materialFormItems"
                      @change="updateSection15MaterialName"
                      label="化学物質名 / Chemical Name"
                      outlined
                      class="sds-input"
                    />
                    <v-combobox
                      :readonly="!isEditing"
                      :value="updatedSection15Cas"
                      :items="casFormItems"
                      @change="updateSection15Cas"
                      :disabled="!updatedSection15MaterialName"
                      label="CAS番号 / CAS Number・CAS RN"
                      outlined
                      multiple
                      chips
                      small-chips
                      deletable-chips
                      class="sds-input"
                    />
                    <v-select
                      :readonly="!isEditing"
                      v-model="updatedSection15.applicable"
                      :items="section15TypeList"
                      label="Type"
                      outlined
                      class="sds-input"
                    ></v-select>
                    <v-select
                      v-model="updatedSection15.law"
                      :readonly="!isEditing"
                      :items="section15List"
                      name="law"
                      label="法令"
                      type="text"
                      hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
                      outlined
                      class="sds-input"
                    ></v-select>
                  </template>
                </v-col>
                <v-col aria-controls="2" class="add-button-position">
                  <v-btn
                    color="primary"
                    height="56"
                    @click="
                      closeEditSection15Modal();
                      editSection15();
                      clearNewSection15Form();
                    "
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
            @click="
              closeEditSection15Modal();
              clearNewSection15Form();
            "
          >
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { cloneDeep } from 'lodash';
import { DateTime } from 'luxon';
import {
  computed,
  onMounted,
  PropType,
  reactive,
  ref,
  onUpdated,
} from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import {
  SdsSection15,
  SdsSection15Cas,
  SdsSection15Material,
} from '@/interfaces/model/admin/sds';
import { NewSdsSection15 } from '@/lib/constructor/model/general/sds';
import { SdsSection3 } from '@/views/components/views/dashboard/SdsTableSection3Admin.vue';
import {
  textFormList,
  section15TypeList,
  section15List,
  section15ConditionallyList,
  materialNameList,
} from '@/lib/formItem';
import {
  isNumberAndAlphabetsAndHyphenArray,
  required,
  onlyNumber,
  requiredSelection,
  hasNoNullText,
  hasNoNullTextArray,
} from '@/lib/rule';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  section15: {
    type: Array as PropType<Array<SdsSection15>>,
    required: true,
    default: () => [],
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

const isValid = ref<boolean>(false);
const form = ref<any | null>(null);
const expanded = ref<Array<boolean>>([0]);
const modalDeleteSection15 = ref<boolean>(false);
const modalRescueSection15 = ref<boolean>(false);
const modalEditSection15 = ref<boolean>(false);

const newSection15 = reactive({...NewSdsSection15})
const newSection15LawList = ref<Array<string>>([]);
const newSection15MaterialName = ref<string>('');
const newSection15Cas = ref<Array<string>>([]);

const updatedSection15 = reactive({...NewSdsSection15})
const updatedSection15Law = ref<string>('');
const updatedSection15MaterialName = ref<string>('');
const updatedSection15Cas = ref<Array<string>>([]);
const materialName = ref<string>('');
const cas = ref<Array<string>>([]);

const section15Index = ref<number>(0);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:section15', data: SdsSection15): void;
}>();

const setNewCas = (e: string | FormItem): void => {
  const materialName = e?.value ?? e ?? '';

  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      if (material.material_name == materialName) {
        for (const cas of material.cas_list) {
          newSection15Cas.value.push(cas.cas_number);
        }
      }
    }
  }
};

const updateNewSection15MaterialName = (e: FormItem | string) => {
  newSection15MaterialName.value = e?.value ?? e ?? '';
};

const updateSection15MaterialName = (e: FormItem | string) => {
  const materialName = e?.value ?? e ?? '';

  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      if (material.material_name == materialName) {
        for (const cas of material.cas_list) {
          updatedSection15Cas.value.push(cas.cas_number);
        }
      }
    }
  }
};

const updateNewSection15Cas = (e: Array<FormItem | string>) => {
  newSection15Cas.value.splice(0);
  e.forEach((cas: FormItem | string) => {
    newSection15Cas.value.push(cas?.value ?? cas ?? '');
  });
};

const updateNewSection15LawList = (e: Array<FormItem | string>) => {
  newSection15LawList.value.splice(0);
  e.forEach((l: FormItem | string) => {
    newSection15LawList.value.push(l?.value ?? l ?? '');
  });
};

const updateSection15Cas = (e: Array<FormItem | string>) => {
  updatedSection15Cas.value.splice(0);
  e.forEach((cas: FormItem | string) => {
    updatedSection15Cas.value.push(cas?.value ?? cas ?? '');
  });
};

const parseSection15 = (section15: SdsSection15): void => {
  updatedSection15Cas.value.splice(0);
  if (section15.material_list.length > 0) {
    updatedSection15MaterialName.value = section15.material_list[0].material_name;
    updatedSection15Cas.value = section15.material_list[0].cas_list.map((cas) => cas.cas_number);
  }

  updatedSection15.applicable = section15.applicable;
  updatedSection15.law = section15.law;
  updatedSection15.regulation1 = section15.regulation1;
  updatedSection15.regulation2 = section15.regulation2;
  updatedSection15.regulation3 = section15.regulation3;
  updatedSection15.regulation4 = section15.regulation4;
  updatedSection15.regulation5 = section15.regulation5;
};

const editSection15 = () => {
  const data = [...cloneDeep(props.section15)];
  data[section15Index.value].applicable = updatedSection15.applicable;
  data[section15Index.value].law = updatedSection15.law;
  if (data[section15Index.value].material_list.length) {
    data[section15Index.value].material_list[0].material_name = updatedSection15MaterialName.value;
    data[section15Index.value].material_list[0].cas_list.splice(0);
    updatedSection15Cas.value.forEach((cas) => {
      data[section15Index.value].material_list[0].cas_list.push({
        id: 0,
        sds_id: props.products[props.productIndex].sds_id,
        sds_section15_material_id: data[section15Index.value].material_list[0].id,
        cas_number: cas,
        created_at: DateTime.utc().toString(),
        updated_at: DateTime.utc().toString(),
        deleted_at: null,
      });
    });
  } else {
    data[section15Index.value].material_list.push({
      id: 0,
      sds_id: props.products[props.productIndex].sds_id,
      sds_section15_id: data[section15Index.value].id,
      material_name: updatedSection15MaterialName.value,
      created_at: DateTime.utc().toString(),
      updated_at: DateTime.utc().toString(),
      deleted_at: null,
      cas_list: updatedSection15Cas.value.map((cas) => {
        return {
          id: 0,
          sds_id: props.products[props.productIndex].sds_id,
          sds_section15_material_id: 0,
          cas_number: cas,
          created_at: DateTime.utc().toString(),
          updated_at: DateTime.utc().toString(),
          deleted_at: null,
        };
      }),
    });
  }

  emits('update:section15', data);
};

const updateIsValid = (e: boolean): void => {
  emits('update:isValid', e);
};

const extractJapaneseLawName = (text: string): string => {
  const parts: Array<string> = text.split(';');
  if (parts.length <= 1) {
    return text;
  }
  return parts[0].trim() + ' ; ' + parts[1].trim();
};

const extractJapaneseRegulationName = (text: string): string => {
  const parts: Array<string> = text.split(';');
  if (parts.length <= 1) {
    return text;
  }
  return parts[0].trim();
};

const addSection15 = () => {
  const data: Array<SdsSection15> = [...props.section15];
  newSection15.sds_id = props.products[props.productIndex].sds_id;
  newSection15.sds_product_id = props.products[props.productIndex].id;
  newSection15LawList.value.forEach((law: string) => {
    data.push({
      ...cloneDeep(newSection15),
      sds_id: props.products[props.productIndex].sds_id,
      sds_product_id: props.products[props.productIndex].id,
      law: law,
      created_at: DateTime.utc().toString(),
      updated_at: DateTime.utc().toString(),
      deleted_at: null,
      material_list: [{
        id: 0,
        sds_id: props.products[props.productIndex].sds_id,
        sds_section15_id: 0,
        material_name: newSection15MaterialName.value,
        created_at: DateTime.utc().toString(),
        updated_at: DateTime.utc().toString(),
        deleted_at: null,
        cas_list: newSection15Cas.value.map((c: string) => {
          return {
            id: 0,
            sds_id: props.products[props.productIndex].sds_id,
            sds_section15_material_id: 0,
            cas_number: c,
            created_at: DateTime.utc().toString(),
            updated_at: DateTime.utc().toString(),
            deleted_at: null,
          };
        }),
      }],
    });
  });

  emits('update:section15', data);
};

const clearNewSection15Form = () => {
  newSection15MaterialName.value = '';
  newSection15Cas.value.splice(0);
  newSection15LawList.value.splice(0);
  newSection15.applicable = false;
  newSection15.law = '';
  newSection15.regulation1 = '';
  newSection15.regulation2 = '';
  newSection15.regulation3 = '';
  newSection15.regulation4 = '';
  newSection15.regulation5 = '';
  newSection15.material_list.splice(0);
};

const deleteSection15Data = (): void => {
  const data = props.section15;
  data[section15Index.value].deleted_at = DateTime.utc().toString();
  data[section15Index.value].material_list.forEach((material: SdsSection15Material) => {
    material.deleted_at = DateTime.utc().toString();
    material.cas_list.forEach((cas: SdsSection15Cas) => {
      cas.deleted_at = DateTime.utc().toString();
    });
  });

  emits('update:section15', data);
};

const rescueSection15Data = (): void => {
  const data = props.section15;
  data[section15Index.value].deleted_at = null;
  data[section15Index.value].material_list.forEach((material: SdsSection15Material) => {
    material.deleted_at = null;
    material.cas_list.forEach((cas: SdsSection15Cas) => {
      cas.deleted_at = null;
    });
  });

  emits('update:section15', data);
};

const openEditSection15Modal = (): void => {
  modalEditSection15.value = true;
};

const closeEditSection15Modal = (): void => {
  modalEditSection15.value = false;
};

const openDeleteSection15Modal = (): void => {
  modalDeleteSection15.value = true;
};

const closeDeleteSection15Modal = (): void => {
  modalDeleteSection15.value = false;
};

const openRescueSection15Modal = (): void => {
  modalRescueSection15.value = true;
};

const closeRescueSection15Modal = (): void => {
  modalRescueSection15.value = false;
};

const materialFormItems = computed((): Array<FormItem> => {
  const material_names: Array<FormItem> = [...materialNameList];

  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      material_names.push({
        text: material.material_name,
        value: material.material_name,
      });
    }
  }

  return material_names;
});

const casFormItems = computed((): Array<FormItem> => {
  const name = newSection15MaterialName.value?.value ?? newSection15MaterialName.value;
  const materialList: Array<SdsSection3Material> = [];
  for (const product of props.products) {
    for (const material of product.sds_section3.material_list) {
      if (material.material_name === name) {
        materialList.push(material);
      }
    }
  }

  const casList: Array<FormItem> = [];
  for (const material of materialList) {
    for (const cas of material.cas_list) {
      casList.push({
        text: cas.cas_number,
        value: cas.cas_number,
      });
    }
  }
  return casList;
});

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
