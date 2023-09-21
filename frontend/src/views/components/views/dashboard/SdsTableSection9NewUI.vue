<template>
  <div>
    <template v-if="isEditing">
      <v-form
        class="flex-table-container"
        v-model="isValidNewSection9"
        @input="updateIsValid"
        ref="form"
      >
        <v-container class="px-5 mt-5">
          <v-row>
            <v-col cols="12">
              <v-combobox
                :rules="[required]"
                :items="textFormList"
                :readonly="!isEditing"
                :value="newSection9.condition"
                @change="updateNewCondition"
                name="condition"
                label="外観 / Appearance"
                type="text"
                outlined
                class="sds-input"
                hint="Enterで入力項目を確定"
              />
              <v-combobox
                :rules="[required]"
                :items="textFormList"
                :readonly="!isEditing"
                :value="newSection9.physical_condition"
                @change="updateNewPhysicalCondition"
                name="physicalState"
                label="物理的状態 / Physical State"
                type="text"
                hint="Enterで入力項目を確定"
                outlined
              />
              <v-combobox
                :rules="[required]"
                :items="textFormList"
                :readonly="!isEditing"
                :value="newSection9.form"
                @change="updateNewForm"
                outlined
                label="形状・性状 / Form"
                class="sds-input"
                type="text"
                hint="Enterで入力項目を確定"
              />

              <template>
                <div class="mt-8">
                  <div class="mb-3 font-weight-bold">引火点</div>
                  <div
                    class="mt-8"
                    v-for="(flashPoint, index) in newSection9.flash_point_list"
                  >
                    <small class="font-weight-bold"
                      >引火点 {{ index + 1 }}</small
                    >
                    <div class="flex-container">
                      <div class="text-field-wrapper">
                        <v-select
                          :rules="[requiredSelection]"
                          :readonly="!isEditing"
                          :items="section9FlashPointList"
                          v-model="flashPoint.flash_point_unit"
                          label="単位"
                          class="select-operator mx-1 text-center"
                        ></v-select>
                        <v-text-field
                          :readonly="!isEditing"
                          v-model="flashPoint.measurement_method"
                          hide-details
                          single-line
                          label="計測方法・測定方法・方法"
                          class="input-border-bottom mx-1"
                        ></v-text-field>
                      </div>
                    </div>
                    <div class="flex-container">
                      <div class="text-field-wrapper">
                        <v-select
                          :readonly="!isEditing"
                          v-model="flashPointInequaritySignList[index]"
                          :rules="[required]"
                          :items="section9InequarityList"
                          name="section9InequarityList"
                          label="引火点不等号"
                          outlined
                          class="sds-input"
                          @change="clearFlashPointInequarity(index)"
                        />
                        <template
                          v-if="flashPointInequaritySignList[index] <= 3 || flashPointInequaritySignList[index] >= 6"
                        >
                          <v-text-field
                            :readonly="!isEditing"
                            v-model.number="flashPoint.flash_point_min"
                            :rules="[isFloat]"
                            hide-details
                            single-line
                            type="text"
                            class="input-border-bottom mx-1"
                            width="100px"
                            :suffix="flashPoint.flash_point_unit"
                          ></v-text-field>
                          <div class="mx-4">
                            {{ inequalityMin(flashPointInequaritySignList[index]) }}
                          </div>
                        </template>
                        <template
                          v-if="flashPointInequaritySignList[index] >= 4"
                        >
                          <v-text-field
                            :readonly="!isEditing"
                            v-model.number="flashPoint.flash_point_max"
                            :rules="[isFloat]"
                            hide-details
                            single-line
                            type="text"
                            class="input-border-bottom mx-1"
                            width="100px"
                            :suffix="flashPoint.flash_point_unit"
                          ></v-text-field>
                          <div class="mx-4">
                            {{ inequalityMax(flashPointInequaritySignList[index]) }}
                          </div>
                        </template>

                        <v-btn
                          @click="deleteFlashPointGroup(index)"
                          x-small
                          fab
                          depressed
                          color="error"
                        >
                          <v-icon>mdi-minus</v-icon>
                        </v-btn>
                      </div>
                    </div>
                  </div>
                  <div>
                    <v-btn
                      @click="addFlashPointToNewSection9"
                      x-small
                      fab
                      depressed
                      color="primary"
                    >
                      <v-icon>mdi-plus</v-icon>
                    </v-btn>
                  </div>
                </div>
              </template>
              <template>
                <div class="mt-8">
                  <div class="mb-3 font-weight-bold">沸点</div>
                  <div
                    class="mt-8"
                    v-for="(boilingPoint, index) in newSection9.boiling_point_list"
                  >
                    <small class="font-weight-bold">沸点 {{ index + 1 }}</small>
                    <div class="flex-container">
                      <div class="text-field-wrapper">
                        <v-select
                          :rules="[requiredSelection]"
                          :readonly="!isEditing"
                          :items="section9FlashPointList"
                          v-model="boilingPoint.boiling_point_unit"
                          label="単位"
                          class="select-operator mx-1 text-center"
                        ></v-select>
                        <v-text-field
                          :readonly="!isEditing"
                          v-model="boilingPoint.measurement_method"
                          hide-details
                          single-line
                          label="計測方法・測定方法・方法"
                          class="input-border-bottom mx-1"
                        ></v-text-field>
                      </div>
                    </div>
                    <div class="flex-container">
                      <div class="text-field-wrapper">
                        <v-select
                          :readonly="!isEditing"
                          v-model="boilingPointInequaritySignList[index]"
                          :rules="[required]"
                          :items="section9InequarityList"
                          name="section9InequarityList"
                          label="沸点不等号"
                          outlined
                          class="sds-input"
                          @change="clearBoilingPointInequarity(index)"
                        />
                        <template
                          v-if="boilingPointInequaritySignList[index] <= 3 || boilingPointInequaritySignList[index] >= 6"
                        >
                          <v-text-field
                            :readonly="!isEditing"
                            v-model.number="boilingPoint.boiling_point_min"
                            :rules="[isFloat]"
                            hide-details
                            single-line
                            type="text"
                            class="input-border-bottom mx-1"
                            width="100px"
                            :suffix="boilingPoint.boiling_point_unit"
                          ></v-text-field>
                          <div class="mx-4">
                            {{ inequalityMin(boilingPointInequaritySignList[index]) }}
                          </div>
                        </template>
                        <template
                          v-if="boilingPointInequaritySignList[index] >= 4"
                        >
                          <v-text-field
                            :readonly="!isEditing"
                            v-model.number="boilingPoint.boiling_point_max"
                            :rules="[isFloat]"
                            hide-details
                            single-line
                            type="text"
                            class="input-border-bottom mx-1"
                            width="100px"
                            :suffix="boilingPoint.boiling_point_unit"
                          ></v-text-field>
                          <div class="mx-4">
                            {{ inequalityMax(boilingPointInequaritySignList[index]) }}
                          </div>
                        </template>
                        <v-btn
                          @click="deleteBoilingPointGroup(index)"
                          x-small
                          fab
                          depressed
                          color="error"
                        >
                          <v-icon>mdi-minus</v-icon>
                        </v-btn>
                      </div>
                    </div>
                  </div>
                  <div>
                    <v-btn
                      @click="addBoilingPointToNewSection9"
                      x-small
                      fab
                      depressed
                      color="primary"
                    >
                      <v-icon>mdi-plus</v-icon>
                    </v-btn>
                  </div>
                </div>
              </template>
            </v-col>
            <v-col aria-controls="2" class="add-button-position">
              <v-btn
                :disabled="!isEditing || !isValidNewSection9"
                @click="addSection9(), clearForm()"
                color="primary"
                height="56"
              >
                以上の物理的及び化学的性質を登録する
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
              >{{ products[productIndex]?.name }}の物理的及び化学的性質</span
            >
          </v-expansion-panel-header>
          <v-divider></v-divider>
          <v-expansion-panel-content class="pt-3 primary-bg">
            <div class="detail-table">
              <v-simple-table>
                <template v-slot:default>
                  <thead>
                    <tr>
                      <th style="width: 13%;">外観</th>
                      <th style="width: 13%;">物理的状態</th>
                      <th style="width: 13%;">形状・性状</th>
                      <th style="width: 13%;">引火点</th>
                      <th style="width: 13%;">計測方法・測定方法・方法</th>
                      <th style="width: 13%;">沸点</th>
                      <th style="width: 13%;">計測方法・測定方法・方法</th>
                      <th style="width: 9%;" v-if="isEditing"></th>
                    </tr>
                  </thead>
                  <tbody>
                    <tr
                      v-for="(s9, index) in section9"
                      :style="{
                        textDecoration: s9.deleted_at ? 'line-through' : 'none',
                      }"
                    >
                      <td>{{ s9.condition }}</td>
                      <td>
                        {{ s9.physical_condition }}
                      </td>
                      <td>{{ s9.form }}</td>
                      <td>
                        <div v-for="(x, j) in parseFlashPointNote(s9)">
                          {{ j+1 }}: {{ x }}
                        </div>
                        <div v-for="(x, j) in s9.flash_point_list">
                          {{ parseFlashPointNote(s9).length + j+1 }}: {{ parseFlashPoint(x) }}
                        </div>
                      </td>
                      <td>
                        <div v-for="(x, j) in parseMeasurementMethodNote(s9)">
                          {{ j+1 }}: {{ x }}
                        </div>
                        <div v-for="(x, j) in s9.flash_point_list">
                          {{ parseMeasurementMethodNote(s9).length + j+1 }}: {{ x.measurement_method }}
                        </div>
                      </td>
                      <td>
                        <div v-for="(x, j) in s9.boiling_point_list">
                          {{ j+1 }}: {{ parseBoilingPoint(x) }}
                        </div>
                      </td>
                      <td>
                        <div v-for="(x, j) in s9.boiling_point_list">
                          {{ j+1 }}: {{ x.measurement_method }}
                        </div>
                      </td>
                      <td v-if="isEditing">
                        <v-btn
                          @click="
                            section9Index = index;
                            openEditSection9Modal();
                            bindSection9();
                          "
                          :disabled="!isEditing || !!s9.deleted_at"
                          x-small
                          fab
                          depressed
                          color="primary"
                          class="mr-2"
                        >
                          <v-icon>mdi-pencil</v-icon>
                        </v-btn>
                        <v-btn
                          v-if="!s9.deleted_at"
                          @click="
                            openDeleteSection9Modal();
                            section9Index = index;
                          "
                          :disabled="!isEditing || !!s9.deleted_at"
                          x-small
                          fab
                          depressed
                          color="error"
                        >
                          <v-icon>mdi-minus</v-icon>
                        </v-btn>
                        <v-btn
                          v-else
                          :disabled="!isEditing || !s9.deleted_at"
                          @click="
                            section15Index = index;
                            openRescueSection9Modal();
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
    <v-dialog v-if="isEditing" v-model="modalDeleteSection9" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          本当に削除しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除する」をクリックすると、データがDBから削除されます。この操作は戻すことができません。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn
            color="error"
            text
            @click="
              deleteSection9();
              closeDeleteSection9Modal();
            "
          >
            削除する
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn color="cancel" text @click="closeDeleteSection9Modal">
            戻る
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalRescueSection9" width="500">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章のデータの削除フラグを外しますか
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          「削除フラグを外す」をクリックすると、データに付与された削除フラグが外されます。<br />
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeRescueSection9Modal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              rescueSection9();
              closeRescueSection9Modal();
            "
          >
            削除フラグを外す
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
    <v-dialog v-if="isEditing" v-model="modalEditSection9">
      <v-card>
        <v-card-title class="text-h5 lighten-2">
          第9章のデータを編集してください
        </v-card-title>

        <v-divider></v-divider>

        <v-card-text>
          <v-form
            class="flex-table-container"
            v-model="isValidUpdatedSection9"
            ref="form"
          >
            <v-container class="px-5 mt-5">
              <v-row>
                <v-col cols="12">
                  <v-combobox
                    :rules="[required]"
                    :items="textFormList"
                    v-model="updatedSection9.condition"
                    name="condition"
                    hide-selected
                    label="外観 / Appearance"
                    type="text"
                    :readonly="!isEditing"
                    outlined
                    hint="Enterで入力項目を確定"
                    class="sds-input"
                  />
                  <v-combobox
                    :rules="[required]"
                    :items="textFormList"
                    v-model="updatedSection9.physical_condition"
                    outlined
                    name="physicalState"
                    label="物理的状態 / Physical State"
                    hint="Enterで入力項目を確定"
                    type="text"
                    :readonly="!isEditing"
                  />
                  <v-combobox
                    :rules="[required]"
                    :readonly="!isEditing"
                    :items="textFormList"
                    v-model="updatedSection9.form"
                    outlined
                    hint="Enterで入力項目を確定"
                    label="形状・性状 / Form"
                    type="text"
                  />

                  <template>
                    <div class="mt-8">
                      <div class="mb-3 font-weight-bold">引火点</div>
                      <div
                        class="mt-8"
                        v-for="(flashPoint, index) in updatedSection9.flash_point_list"
                      >
                        <small class="font-weight-bold"
                          >引火点 {{ index + 1 }}</small
                        >
                        <div class="flex-container">
                          <div class="text-field-wrapper">
                            <v-select
                              :rules="[requiredSelection]"
                              :readonly="!isEditing"
                              :items="section9FlashPointList"
                              v-model="flashPoint.flash_point_unit"
                              label="単位"
                              class="select-operator mx-1 text-center"
                            ></v-select>
                            <v-text-field
                              :readonly="!isEditing"
                              v-model="flashPoint.measurement_method"
                              hide-details
                              single-line
                              label="計測方法・測定方法・方法"
                              class="input-border-bottom mx-1"
                            ></v-text-field>
                          </div>
                        </div>
                        <div class="flex-container">
                          <div class="text-field-wrapper">
                            <v-select
                              :readonly="!isEditing"
                              v-model="updatedFlashPointInequaritySignList[index]"
                              :rules="[required]"
                              :items="section9InequarityList"
                              name="section9InequarityList"
                              label="引火点不等号"
                              outlined
                              class="sds-input"
                              @change="clearUpdatedFlashPointInequarity(index)"
                            />
                            <template
                              v-if="updatedFlashPointInequaritySignList[index] <= 3 || updatedFlashPointInequaritySignList[index] >= 6"
                            >
                              <v-text-field
                                :readonly="!isEditing"
                                v-model.number="flashPoint.flash_point_min"
                                :rules="[isFloat]"
                                hide-details
                                single-line
                                type="text"
                                class="input-border-bottom mx-1"
                                width="100px"
                                :suffix="flashPoint.flash_point_unit"
                              ></v-text-field>
                              <div class="mx-4">
                                {{ inequalityMin(updatedFlashPointInequaritySignList[index]) }}
                              </div>
                            </template>
                            <template
                              v-if="updatedFlashPointInequaritySignList[index] >= 4"
                            >
                              <v-text-field
                                :readonly="!isEditing"
                                v-model.number="flashPoint.flash_point_max"
                                :rules="[isFloat]"
                                hide-details
                                single-line
                                type="text"
                                class="input-border-bottom mx-1"
                                width="100px"
                                :suffix="flashPoint.flash_point_unit"
                              ></v-text-field>
                              <div class="mx-4">
                                {{ inequalityMax(updatedFlashPointInequaritySignList[index]) }}
                              </div>
                            </template>

                            <v-btn
                              @click="deleteUpdatedFlashPointGroup(index)"
                              x-small
                              fab
                              depressed
                              color="error"
                            >
                              <v-icon>mdi-minus</v-icon>
                            </v-btn>
                          </div>
                        </div>
                      </div>
                      <div>
                        <v-btn
                          @click="addFlashPointToUpdatedSection9"
                          x-small
                          fab
                          depressed
                          color="primary"
                        >
                          <v-icon>mdi-plus</v-icon>
                        </v-btn>
                      </div>
                    </div>
                  </template>
                  <template>
                    <div class="mt-8">
                      <div class="mb-3 font-weight-bold">沸点</div>
                      <div
                        class="mt-8"
                        v-for="(boilingPoint, index) in updatedSection9.boiling_point_list"
                      >
                        <small class="font-weight-bold">沸点 {{ index + 1 }}</small>
                        <div class="flex-container">
                          <div class="text-field-wrapper">
                            <v-select
                              :rules="[requiredSelection]"
                              :readonly="!isEditing"
                              :items="section9FlashPointList"
                              v-model="boilingPoint.boiling_point_unit"
                              label="単位"
                              class="select-operator mx-1 text-center"
                            ></v-select>
                            <v-text-field
                              :readonly="!isEditing"
                              v-model="boilingPoint.measurement_method"
                              hide-details
                              single-line
                              label="計測方法・測定方法・方法"
                              class="input-border-bottom mx-1"
                            ></v-text-field>
                          </div>
                        </div>
                        <div class="flex-container">
                          <div class="text-field-wrapper">
                            <v-select
                              :readonly="!isEditing"
                              v-model="updatedBoilingPointInequaritySignList[index]"
                              :rules="[required]"
                              :items="section9InequarityList"
                              name="section9InequarityList"
                              label="沸点不等号"
                              outlined
                              class="sds-input"
                              @change="clearUpdatedBoilingPointInequarity(index)"
                            />
                            <template
                              v-if="updatedBoilingPointInequaritySignList[index] <= 3 || updatedBoilingPointInequaritySignList[index] >= 6"
                            >
                              <v-text-field
                                :readonly="!isEditing"
                                v-model.number="boilingPoint.boiling_point_min"
                                :rules="[isFloat]"
                                hide-details
                                single-line
                                type="text"
                                class="input-border-bottom mx-1"
                                width="100px"
                                :suffix="boilingPoint.boiling_point_unit"
                              ></v-text-field>
                              <div class="mx-4">
                                {{ inequalityMin(updatedBoilingPointInequaritySignList[index]) }}
                              </div>
                            </template>
                            <template
                              v-if="updatedBoilingPointInequaritySignList[index] >= 4"
                            >
                              <v-text-field
                                :readonly="!isEditing"
                                v-model.number="boilingPoint.boiling_point_max"
                                :rules="[isFloat]"
                                hide-details
                                single-line
                                type="text"
                                class="input-border-bottom mx-1"
                                width="100px"
                                :suffix="boilingPoint.boiling_point_unit"
                              ></v-text-field>
                              <div class="mx-4">
                                {{ inequalityMax(updatedBoilingPointInequaritySignList[index]) }}
                              </div>
                            </template>
                            <v-btn
                              @click="deleteUpdatedBoilingPointGroup(index)"
                              x-small
                              fab
                              depressed
                              color="error"
                            >
                              <v-icon>mdi-minus</v-icon>
                            </v-btn>
                          </div>
                        </div>
                      </div>
                      <div>
                        <v-btn
                          @click="addBoilingPointToUpdatedSection9"
                          x-small
                          fab
                          depressed
                          color="primary"
                        >
                          <v-icon>mdi-plus</v-icon>
                        </v-btn>
                      </div>
                    </div>
                  </template>
                </v-col>
              </v-row>
            </v-container>
          </v-form>
        </v-card-text>

        <v-card-actions>
          <v-btn color="cancel" text @click="closeEditSection9Modal">
            戻る
          </v-btn>
          <v-spacer></v-spacer>
          <v-btn
            color="primary"
            text
            @click="
              editSection9();
              closeEditSection9Modal();
            "
          >
            変更する
          </v-btn>
        </v-card-actions>
      </v-card>
    </v-dialog>
  </div>
</template>

<script setup lang="ts">
import { DateTime } from 'luxon';
import {
  computed,
  onMounted,
  PropType,
  reactive,
  ref,
  onUpdated,
} from 'vue'

import {
  SdsSection9,
  SdsSection9FlashPoint,
  SdsSection9BoilingPoint,
} from '@/interfaces/model/admin/sds';
import { NewSdsSection9 } from '@/lib/constructor/model/general/sds';
import { formatInequality } from '@/lib/formatter';
import { TEMPERATURE_MINIMUM, TEMPERATURE_MAXIMUM } from '@/lib/constant';
import { FormItem } from '@/interfaces/lib/model';
import {
  textFormList,
  section9InequarityList,
  section9FlashPointList,
  section9BoilingPointList,
} from '@/lib/formItem';
import {
  isNumberAndHyphenArray,
  requiredSelection,
  required,
  isFloat,
} from '@/lib/rule';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  section9: {
    type: Array as PropType<Array<SdsSection9>>,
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
const isValidNewSection9 = ref<boolean>(false);
const isValidUpdatedSection9 = ref<boolean>(false);
const form = ref<string>('');
const expanded = ref<Array<boolean>>([0]);

const condition = ref<string>('');
const newSection9 = reactive<SdsSection9>(structuredClone(NewSdsSection9))
const updatedSection9 = reactive<SdsSection9>(structuredClone(NewSdsSection9))
const flashPointInequaritySignList = ref<Array<number>>([]);
const boilingPointInequaritySignList = ref<Array<number>>([]);
const updatedFlashPointInequaritySignList = ref<Array<number>>([]);
const updatedBoilingPointInequaritySignList = ref<Array<number>>([]);
const physical_condition = ref<string>('');
const section9_form = ref<string>('');

const section9Index = ref<number>(0);

const modalDeleteSection9 = ref<boolean>(false);
const modalRescueSection9 = ref<boolean>(false);
const modalEditSection9 = ref<boolean>(false);

const openDeleteSection9Modal = (): void => {
  modalDeleteSection9.value = true;
};

const closeDeleteSection9Modal = (): void => {
  modalDeleteSection9.value = false;
};

const openRescueSection9Modal = (): void => {
  modalRescueSection9.value = true;
};

const closeRescueSection9Modal = (): void => {
  modalRescueSection9.value = false;
};

const openEditSection9Modal = (): void => {
  modalEditSection9.value = true;
};

const closeEditSection9Modal = (): void => {
  modalEditSection9.value = false;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:section9', data: Array<SdsSection9>): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateNewCondition = (e: string | FormItem) => {
  newSection9.condition = e?.value ?? e ?? '';
};

const updateNewPhysicalCondition = (e: string | FormItem) => {
  newSection9.physical_condition = e?.value ?? e ?? '';
};

const updateNewForm = (e: string | FormItem) => {
  newSection9.form = e?.value ?? e ?? '';
};

const updateNewFlashPointInequarity = (index: number): void => {
  newSection9.flash_point_list[index].flash_point_min = 0;
  newSection9.flash_point_list[index].flash_point_max = 0;
};

const clearFlashPointInequarity = (index: number): void => {
  newSection9.flash_point_list[index].flash_point_min = 0;
  newSection9.flash_point_list[index].flash_point_max = 0;
};

const clearUpdatedFlashPointInequarity = (index: number): void => {
  updatedSection9.flash_point_list[index].flash_point_min = 0;
  updatedSection9.flash_point_list[index].flash_point_max = 0;
};

const clearUpdatedBoilingPointInequarity = (index: number): void => {
  updatedSection9.boiling_point_list[index].boiling_point_min = 0;
  updatedSection9.boiling_point_list[index].boiling_point_max = 0;
};

const clearBoilingPointInequarity = (index: number): void => {
  newSection9.boiling_point_list[index].boiling_point_min = 0;
  newSection9.boiling_point_list[index].boiling_point_max = 0;
};

const bindSection9 = () => {
  updatedSection9.id = props.section9[section9Index.value].id;
  updatedSection9.sds_id = props.section9[section9Index.value].sds_id;
  updatedSection9.condition = props.section9[section9Index.value].condition;
  updatedSection9.physical_condition = props.section9[section9Index.value].physical_condition;
  updatedSection9.form = props.section9[section9Index.value].form;
  updatedSection9.measurement_method = props.section9[section9Index.value].measurement_method;
  updatedSection9.created_at = props.section9[section9Index.value].created_at;
  updatedSection9.updated_at = props.section9[section9Index.value].updated_at;
  updatedSection9.deleted_at = props.section9[section9Index.value].deleted_at;
  updatedSection9.flash_point_list = structuredClone(props.section9[section9Index.value].flash_point_list);
  updatedSection9.boiling_point_list = structuredClone(props.section9[section9Index.value].boiling_point_list);

  updatedSection9.flash_point_list.forEach((flashPoint: SdsSection9FlashPoint, index: number) => {
    if (flashPoint.flash_point_min == flashPoint.flash_point_max) {
      updatedFlashPointInequaritySignList.value.push(1);
    } else if (flashPoint.flash_point_max == TEMPERATURE_MAXIMUM) {
      switch (flashPoint.flash_point_inequarity_sign_min) {
        case '≧':
          updatedFlashPointInequaritySignList.value.push(2);
          break;
        case '>':
          updatedFlashPointInequaritySignList.value.push(3);
          break;
        default:
          updatedFlashPointInequaritySignList.value.push(9);
          break;
      }
    } else if (flashPoint.flash_point_min == TEMPERATURE_MINIMUM) {
      switch (flashPoint.flash_point_inequarity_sign_max) {
        case '≦':
          updatedFlashPointInequaritySignList.value.push(4);
          break;
        case '<':
          updatedFlashPointInequaritySignList.value.push(5);
          break;
        default:
          updatedFlashPointInequaritySignList.value.push(9);
          break;
      }
    } else {
      if (flashPoint.flash_point_inequarity_sign_min == '≧' && flashPoint.flash_point_inequarity_sign_max == '≦') {
        updatedFlashPointInequaritySignList.value.push(6);
      } else if (flashPoint.flash_point_inequarity_sign_min == '≧' && flashPoint.flash_point_inequarity_sign_max == '<') {
        updatedFlashPointInequaritySignList.value.push(7);
      } else if (flashPoint.flash_point_inequarity_sign_min == '>' && flashPoint.flash_point_inequarity_sign_max == '≦') {
        updatedFlashPointInequaritySignList.value.push(8);
      } else if (flashPoint.flash_point_inequarity_sign_min == '>' && flashPoint.flash_point_inequarity_sign_max == '<') {
        updatedFlashPointInequaritySignList.value.push(9);
      } else {
        updatedFlashPointInequaritySignList.value.push(9);
      }
    }
  })
  updatedSection9.boiling_point_list.forEach((boilingPoint: SdsSection9BoilingPoint, index: number) => {
    if (boilingPoint.boiling_point_min == boilingPoint.boiling_point_max) {
      updatedBoilingPointInequaritySignList.value.push(1);
    } else if (boilingPoint.boiling_point_max == TEMPERATURE_MAXIMUM) {
      switch (boilingPoint.boiling_point_inequarity_sign_min) {
        case '≧':
          updatedBoilingPointInequaritySignList.value.push(2);
          break;
        case '>':
          updatedBoilingPointInequaritySignList.value.push(3);
          break;
        default:
          updatedBoilingPointInequaritySignList.value.push(9);
          break;
      }
    } else if (boilingPoint.boiling_point_min == TEMPERATURE_MINIMUM) {
      switch (boilingPoint.boiling_point_inequarity_sign_max) {
        case '≦':
          updatedBoilingPointInequaritySignList.value.push(4);
          break;
        case '<':
          updatedBoilingPointInequaritySignList.value.push(5);
          break;
        default:
          updatedBoilingPointInequaritySignList.value.push(9);
          break;
      }
    } else {
      if (boilingPoint.boiling_point_inequarity_sign_min == '≧' && boilingPoint.boiling_point_inequarity_sign_max == '≦') {
        updatedBoilingPointInequaritySignList.value.push(6);
      } else if (boilingPoint.boiling_point_inequarity_sign_min == '≧' && boilingPoint.boiling_point_inequarity_sign_max == '<') {
        updatedBoilingPointInequaritySignList.value.push(7);
      } else if (boilingPoint.boiling_point_inequarity_sign_min == '>' && boilingPoint.boiling_point_inequarity_sign_max == '≦') {
        updatedBoilingPointInequaritySignList.value.push(8);
      } else if (boilingPoint.boiling_point_inequarity_sign_min == '>' && boilingPoint.boiling_point_inequarity_sign_max == '<') {
        updatedBoilingPointInequaritySignList.value.push(9);
      } else {
        updatedBoilingPointInequaritySignList.value.push(9);
      }
    }
  });
};

const addFlashPointToNewSection9 = () => {
  newSection9.flash_point_list.push({
    id: 0,
    sds_id: props.products[props.productIndex].sds_id,
    sds_section9_id: newSection9.id,
    flash_point: '',
    flash_point_inequarity_sign_min: '=',
    flash_point_inequarity_sign_max: '=',
    flash_point_min: 0,
    flash_point_max: 0,
    flash_point_unit: '℃',
    measurement_method: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  flashPointInequaritySignList.value.push(1);
};

const addBoilingPointToNewSection9 = () => {
  newSection9.boiling_point_list.push({
    id: 0,
    sds_id: props.products[props.productIndex].sds_id,
    sds_section9_id: newSection9.id,
    boiling_point: '',
    boiling_point_inequarity_sign_min: '=',
    boiling_point_inequarity_sign_max: '=',
    boiling_point_min: 0,
    boiling_point_max: 0,
    boiling_point_unit: '℃',
    measurement_method: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  boilingPointInequaritySignList.value.push(1);
};

const addFlashPointToUpdatedSection9 = () => {
  updatedSection9.flash_point_list.push({
    id: 0,
    sds_id: props.products[props.productIndex].sds_id,
    sds_section9_id: newSection9.id,
    flash_point: '',
    flash_point_inequarity_sign_min: '=',
    flash_point_inequarity_sign_max: '=',
    flash_point_min: 0,
    flash_point_max: 0,
    flash_point_unit: '℃',
    measurement_method: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  updatedFlashPointInequaritySignList.value.push(1);
};

const addBoilingPointToUpdatedSection9 = () => {
  updatedSection9.boiling_point_list.push({
    id: 0,
    sds_id: props.products[props.productIndex].sds_id,
    sds_section9_id: newSection9.id,
    boiling_point: '',
    boiling_point_inequarity_sign_min: '=',
    boiling_point_inequarity_sign_max: '=',
    boiling_point_min: 0,
    boiling_point_max: 0,
    boiling_point_unit: '℃',
    measurement_method: '',
    created_at: '',
    updated_at: '',
    deleted_at: null,
  });
  updatedBoilingPointInequaritySignList.value.push(1);
};

const deleteFlashPointGroup = (index: number) => {
  newSection9.flash_point_list.splice(index, 1);
};

const deleteBoilingPointGroup = (index: number) => {
  newSection9.boiling_point_list.splice(index, 1);
};

const deleteUpdatedFlashPointGroup = (index: number) => {
  updatedSection9.flash_point_list.splice(index, 1);
};

const deleteUpdatedBoilingPointGroup = (index: number) => {
  updatedSection9.boiling_point_list.splice(index, 1);
};

const clearForm = () => {
  newSection9.condition = '';
  newSection9.flash_point = '';
  newSection9.form = '';
  newSection9.measurement_method = '';
  newSection9.physical_condition = '';
  newSection9.flash_point_list.splice(0);
  newSection9.boiling_point_list.splice(0);

  flashPointInequaritySignList.value.splice(0);
  boilingPointInequaritySignList.value.splice(0);
};

const addSection9 = () => {
  flashPointInequaritySignList.value.forEach((inequality: number, index: number) => {
    switch (inequality) {
      case 1:
        newSection9.flash_point_list[index].flash_point_max = newSection9.flash_point_list[index].flash_point_min;
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '=';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '=';
        break;
      case 2:
        newSection9.flash_point_list[index].flash_point_max = TEMPERATURE_MAXIMUM;
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '≧';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '≦';
        break;
      case 3:
        newSection9.flash_point_list[index].flash_point_max = TEMPERATURE_MAXIMUM;
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '>';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '≦';
        break;
      case 4:
        newSection9.flash_point_list[index].flash_point_min = TEMPERATURE_MINIMUM;
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '≧';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '≦';
        break;
      case 5:
        newSection9.flash_point_list[index].flash_point_min = TEMPERATURE_MINIMUM;
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '≧';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '<';
        break;
      case 6:
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '≧';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '≦';
        break;
      case 7:
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '≧';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '<';
        break;
      case 8:
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '>';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '≦';
        break;
      case 9:
        newSection9.flash_point_list[index].flash_point_inequarity_sign_min = '>';
        newSection9.flash_point_list[index].flash_point_inequarity_sign_max = '<';
        break;
      default:
        break;
    }
  });
  boilingPointInequaritySignList.value.forEach((inequality: number, index: number) => {
    switch (inequality) {
      case 1:
        newSection9.boiling_point_list[index].boiling_point_max = newSection9.boiling_point_list[index].boiling_point_min;
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '=';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '=';
        break;
      case 2:
        newSection9.boiling_point_list[index].boiling_point_max = TEMPERATURE_MAXIMUM;
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '≧';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '≦';
        break;
      case 3:
        newSection9.boiling_point_list[index].boiling_point_max = TEMPERATURE_MAXIMUM;
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '>';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '≦';
        break;
      case 4:
        newSection9.boiling_point_list[index].boiling_point_min = TEMPERATURE_MINIMUM;
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '≧';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '≦';
        break;
      case 5:
        newSection9.boiling_point_list[index].boiling_point_min = TEMPERATURE_MINIMUM;
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '≧';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '<';
        break;
      case 6:
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '≧';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '≦';
        break;
      case 7:
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '≧';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '<';
        break;
      case 8:
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '>';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '≦';
        break;
      case 9:
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_min = '>';
        newSection9.boiling_point_list[index].boiling_point_inequarity_sign_max = '<';
        break;
      default:
        break;
    }
  });
  newSection9.sds_id = props.products[props.productIndex].sds_id;
  newSection9.sds_product_id = props.products[props.productIndex].id;

  const data: Array<SdsSection9> = [...props.section9];
  data.push(structuredClone(newSection9));

  emits('update:section9', data);
};

const editSection9 = () => {
  const data: Array<SdsSection9> = [...props.section9];
  data[section9Index.value].condition = updatedSection9.condition;
  data[section9Index.value].physical_condition = updatedSection9.physical_condition;
  data[section9Index.value].form = updatedSection9.form;
  data[section9Index.value].measurement_method = updatedSection9.measurement_method;
  data[section9Index.value].flash_point_list = updatedSection9.flash_point_list;
  data[section9Index.value].boiling_point_list = updatedSection9.boiling_point_list;

  emits('update:section9', data);
};

const deleteSection9 = (): void => {
  const data = props.section9;
  data[section9Index.value].deleted_at = DateTime.utc().toString();
  for (const flashPoint of data[section9Index.value]
    .flash_point_list) {
    flashPoint.deleted_at = DateTime.utc().toString();
  }
  for (const boilingPoint of data[section9Index.value]
    .boiling_point_list) {
    boilingPoint.deleted_at = DateTime.utc().toString();
  }

  emits('update:section9', data);
};

const rescueSection9 = (): void => {
  const data = props.section9;
  data[section9Index.value].deleted_at = null;
  for (const flashPoint of data[section9Index.value]
    .flash_point_list) {
    flashPoint.deleted_at = null;
  }
  for (const boilingPoint of data[section9Index.value]
    .boiling_point_list) {
    boilingPoint.deleted_at = null;
  }

  emits('update:section9', data);
};

const inequalityMin = (inequarityMin: number): string => {
  switch (inequarityMin) {
    case 1:
      return 'と等しい(=)';
    case 2:
      return '以上(≧)';
    case 3:
      return 'より大きい(>)';
    case 4:
      return '';
    case 5:
      return '';
    case 6:
      return '以上(≧)';
    case 7:
      return '以上(≧)';
    case 8:
      return 'より大きい(>)';
    case 9:
      return 'より大きい(>)';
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
      return '以下(≦)';
    case 5:
      return '未満(<)';
    case 6:
      return '以下(≦)';
    case 7:
      return '未満(<)';
    case 8:
      return '以下(≦)';
    case 9:
      return '未満(<)';
    default:
      return '';
  }
};

const parseFlashPoint = (fp: SdsSection9FlashPoint):string => {
  let parsedFlashPoint = '';
  if (fp.flash_point_inequarity_sign_min == '=') {
    parsedFlashPoint = `${fp.flash_point_min}${fp.flash_point_unit}${formatInequality(fp.flash_point_inequarity_sign_min)}`;
  } else {
    if (fp.flash_point_min != TEMPERATURE_MINIMUM) {
      parsedFlashPoint += `${fp.flash_point_min}${fp.flash_point_unit}${formatInequality(fp.flash_point_inequarity_sign_min)}`;
    }
    if (fp.flash_point_max != TEMPERATURE_MAXIMUM) {
      parsedFlashPoint += `${fp.flash_point_max}${fp.flash_point_unit}${formatInequality(fp.flash_point_inequarity_sign_max)}`;
    }
  }
  return parsedFlashPoint;
};

const parseBoilingPoint = (bp: SdsSection9BoilingPoint):string => {
  let parsedBoilingPoint = '';
  if (bp.boiling_point_inequarity_sign_min == '=') {
    parsedBoilingPoint = `${bp.boiling_point_min}${bp.boiling_point_unit}${formatInequality(bp.boiling_point_inequarity_sign_min)}`;
  } else {
    if (bp.boiling_point_min != TEMPERATURE_MINIMUM) {
      parsedBoilingPoint += `${bp.boiling_point_min}${bp.boiling_point_unit}${formatInequality(bp.boiling_point_inequarity_sign_min)}`;
    }
    if (bp.boiling_point_max != TEMPERATURE_MAXIMUM) {
      parsedBoilingPoint += `${bp.boiling_point_max}${bp.boiling_point_unit}${formatInequality(bp.boiling_point_inequarity_sign_max)}`;
    }
  }
  return parsedBoilingPoint;
};

const parseFlashPointNote = (fp: SdsSection9): Array<string> => {
  return fp.flash_point.split('|').filter((note: string) => note != '');
};

const parseMeasurementMethodNote = (fp: SdsSection9): Array<string> => {
  return fp.measurement_method.split('|').filter((note: string) => note != '');
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
<style scoped>
.text-field-input-right >>> input {
  text-align: right;
}
</style>
