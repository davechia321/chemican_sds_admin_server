<template>
  <v-form v-model="isValid" @input="updateIsValid" ref="form">
    <v-simple-table class="pl-5 pr-5 pb-5" style="position: relative">
      <v-overlay absolute :value="!!data.deleted_at" opacity="0.2"
        >削除するアイテム</v-overlay
      >
      <tbody>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">
            外観
            <v-avatar size="20" color="primary" style="color: white;">{{ index + 1 }}</v-avatar>
          </td>
          <td>
            <v-combobox
              :rules="[hasNoNullText, required, requiredSelection]"
              :items="textFormList"
              :value="data.condition"
              @change="updateAppearance"
              name="appearance"
              hide-selected
              label="外観"
              type="text"
              chips
              :readonly="!isEditing"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">物理的状態</td>
          <td>
            <v-combobox
              :rules="[hasNoNullText, required, requiredSelection]"
              :items="textFormList"
              :value="data.physical_condition"
              hide-selected
              @change="updatePhysicalState"
              name="physicalState"
              label="物理的状態"
              type="text"
              chips
              :readonly="!isEditing"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing">
            <v-dialog v-model="deleteSection9Modal" width="500">
              <template v-slot:activator="dialogActivator">
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="openDeleteSection9Modal"
                  v-on="dialogActivator.on"
                  v-bind="dialogActivator.attrs"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </template>

              <v-card>
                <v-card-title class="text-h5 lighten-2">
                  第9章のデータを削除しますか
                </v-card-title>

                <v-divider></v-divider>

                <v-card-text>
                  「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
                  <p>削除するデータ</p>
                  外観: {{ data.condition }}<br />
                  物理的状態: {{ data.physical_condition }}<br />
                  形状・性状: {{ data.form }}<br />
                  引火点及び計測方法・測定方法・方法: {{ data.flash_point
                  }}<br />
                  計測方法・測定方法・方法: {{ data.measurement_method }}<br />
                </v-card-text>

                <v-card-actions>
                  <v-btn
                    color="error"
                    text
                    @click="deleteData(), closeDeleteSection9Modal()"
                  >
                    削除する
                  </v-btn>
                  <v-spacer></v-spacer>
                  <v-btn color="gray" text @click="closeDeleteSection9Modal">
                    キャンセル
                  </v-btn>
                </v-card-actions>
              </v-card>
            </v-dialog>
          </td>
          <td class="content-item-title col-4">形状・性状</td>
          <td>
            <v-combobox
              :rules="[hasNoNullText, required, requiredSelection]"
              :items="textFormList"
              :value="data.form"
              @change="updateForm"
              hide-selected
              name="form"
              label="形状・性状"
              type="text"
              chips
              :readonly="!isEditing"
            />
          </td>
        </tr>
        <tr>
          <td class="col-1" v-if="isEditing"></td>
          <td class="content-item-title col-4">
            引火点及び計測方法・測定方法・方法
          </td>
          <td>
            <v-row v-for="(flashPoint, i) in flashPointValue" :key="i">
              <v-col
                cols="2"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn
                  fab
                  color="error"
                  x-small
                  @click="openDeleteFlashPointAndMeasurementModal"
                >
                  <v-icon> mdi-minus </v-icon>
                </v-btn>
              </v-col>
              <v-col cols="5">
                <v-combobox
                  :readonly="!isEditing"
                  :items="textFormList"
                  :value="flashPoint"
                  :rules="[hasNoNullText]"
                  @change="updateFlashPoint($event, i)"
                  name="flashPoint"
                  label="引火点"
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
                  :readonly="!isEditing"
                  :items="textFormList"
                  :value="measurementMethodValue[i]"
                  :rules="[hasNoNullText]"
                  @change="updateMeasurementMethod($event, i)"
                  name="measurementMethod"
                  label="計測方法・測定方法・方法"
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
            </v-row>
            <v-row>
              <v-col
                cols="12"
                class="d-flex justify-center align-center"
                v-if="isEditing"
              >
                <v-btn fab color="primary" x-small @click="addFlashPoint">
                  <v-icon> mdi-plus </v-icon>
                </v-btn>
              </v-col>
            </v-row>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
    <v-dialog
      v-if="isEditing && deleteFlashPointAndMeasurementModal"
      v-model="deleteFlashPointAndMeasurementModal"
      width="500"
    >
      <template v-slot:activator="dialogActivator">
        <v-btn
          fab
          color="error"
          x-small
          @click="openDeleteFlashPointAndMeasurementModal"
          v-on="dialogActivator.on"
          v-bind="dialogActivator.attrs"
        >
          <v-icon> mdi-minus </v-icon>
        </v-btn>
      </template>

      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章の引火点及び計測方法・測定方法・方法のデータを削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
          <p>削除するデータ</p>
          引火点: {{ flashPointValue[selectedFlashPointAndMeasurementIndex]
          }}<br />
          測定方法:
          {{ measurementMethodValue[selectedFlashPointAndMeasurementIndex]
          }}<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteFlashPoint(selectedFlashPointAndMeasurementIndex),
                closeDeleteFlashPointAndMeasurementModal()
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="gray"
            text
            @click="closeDeleteFlashPointAndMeasurementModal()"
          >
            キャンセル
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </v-form>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import { PropType, ref, computed, onMounted, onUpdated } from 'vue';

import { hasNoNullText, requiredSelection, required } from '@/lib/rule';
import { textFormList } from '@/lib/formItem';
import { FormItem } from '@/interfaces/lib/model';

export interface SdsSection9 {
  id: number;
  sds_id: string;
  sds_product_id: number;
  condition: string;
  flash_point: string;
  physical_condition: string;
  form: string;
  measurement_method: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  data: {
    type: Object as PropType<SdsSection9>,
    required: true,
    default: () => {},
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
  index: {
    type: Number,
    required: true,
    default: 0,
  },
});

const form = ref<any | null>(null);
const selectedFlashPointAndMeasurementIndex = ref<number>(0);
const isValid = ref<boolean>(false);
const deleteSection9Modal = ref<boolean>(false);
const deleteFlashPointAndMeasurementModal = ref<boolean>(false);

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:data', data: SdsSection9): void;
}>();

const openDeleteFlashPointAndMeasurementModal = (): void => {
  deleteFlashPointAndMeasurementModal.value = true;
};

const closeDeleteFlashPointAndMeasurementModal = (): void => {
  deleteFlashPointAndMeasurementModal.value = false;
};

const openDeleteSection9Modal = (): void => {
  deleteSection9Modal.value = true;
};

const closeDeleteSection9Modal = (): void => {
  deleteSection9Modal.value = false;
};

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateAppearance = (e: null | string | FormItem) => {
  const data = { ...props.data };
  if (e == null) {
    data.condition = '';
  } else if (typeof e == 'string') {
    data.condition = e;
  } else {
    data.condition = String(e.value);
  }

  emits('update:data', data);
};

const updatePhysicalState = (e: null | string | FormItem) => {
  const data = { ...props.data };
  if (e == null) {
    data.physical_condition = '';
  } else if (typeof e == 'string') {
    data.physical_condition = e;
  } else {
    data.physical_condition = String(e.value);
  }

  emits('update:data', data);
};

const updateForm = (e: null | string | FormItem) => {
  const data = { ...props.data };
  if (e == null) {
    data.form = '';
  } else if (typeof e == 'string') {
    data.form = e;
  } else {
    data.form = String(e.value);
  }

  emits('update:data', data);
};

const flashPointValue = computed((): Array<string> => {
  const flashPoint = props.data.flash_point;
  return flashPoint.split('|').filter((x) => x != '');
});

const updateFlashPoint = (e: Array<null | string | FormItem>, i: number) => {
  const data = { ...props.data };

  const flashPointList: Array<string> = flashPointValue.value;
  if (e == null) {
    flashPointList[i] = '-';
  } else if (typeof e == 'string') {
    flashPointList[i] = e;
  } else {
    // @ts-ignore
    flashPointList[i] = String(e.value);
  }

  data.flash_point = flashPointList.join('|');

  emits('update:data', data);
};

const measurementMethodValue = computed((): Array<string> => {
  const measurementMethod = props.data.measurement_method;
  return measurementMethod.split('|').filter((x) => x != '');
});

const updateMeasurementMethod = (e: null | string | FormItem, i: number) => {
  const data = { ...props.data };

  const measurementMethodList: Array<string> = measurementMethodValue.value;
  if (e == null) {
    measurementMethodList[i] = '-';
  } else if (typeof e == 'string') {
    measurementMethodList[i] = e;
  } else {
    measurementMethodList[i] = String(e.value);
  }

  data.measurement_method = measurementMethodList.join('|');

  emits('update:data', data);
};

const addFlashPoint = () => {
  const data = { ...props.data };

  const flashPoint = [...flashPointValue.value];
  flashPoint.push('-');
  data.flash_point = flashPoint.join('|');

  const measurementMethod = [...measurementMethodValue.value];
  measurementMethod.push('-');
  data.measurement_method = measurementMethod.join('|');

  emits('update:data', data);
};

const deleteFlashPoint = (i: number) => {
  const data = { ...props.data };

  let flashPoint = [...flashPointValue.value];
  flashPoint.splice(i, 1);
  data.flash_point = flashPoint.join('|');

  let measurementMethod = [...measurementMethodValue.value];
  measurementMethod.splice(i, 1);
  data.measurement_method = measurementMethod.join('|');

  emits('update:data', data);
};

const deleteData = (): void => {
  const data = { ...props.data };

  data.deleted_at = DateTime.local().toString();

  emits('update:data', data);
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
