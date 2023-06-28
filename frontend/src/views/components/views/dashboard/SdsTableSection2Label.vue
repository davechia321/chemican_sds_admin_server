<template>
  <v-form
    class="sds-table-section2"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-container class="pl-5 pr-5 pb-5" :class="isEditing ? 'editable' : ''">
      <v-row no-gutters>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/bomb.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.bomb)}`"
            :height="height"
            :width="width"
            @click="updateBomb(!sdsSection2Label.bomb)"
          />
          <p class="content-item-title">爆弾の爆発</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/fire.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.fire)}`"
            :height="height"
            :width="width"
            @click="updateFire(!sdsSection2Label.fire)"
          />
          <p class="content-item-title">炎</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/fire_circle.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.fire_circle)}`"
            :height="height"
            :width="width"
            @click="updateFireCircle(!sdsSection2Label.fire_circle)"
          />
          <p class="content-item-title">円上の炎</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/gas.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.gas)}`"
            :height="height"
            :width="width"
            @click="updateGas(!sdsSection2Label.gas)"
          />
          <p class="content-item-title">ガスボンベ</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/corrosion.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.corrosion)}`"
            :height="height"
            :width="width"
            @click="updateCorrosion(!sdsSection2Label.corrosion)"
          />
          <p class="content-item-title">腐食性</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/toxic.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.toxic)}`"
            :height="height"
            :width="width"
            @click="updateToxic(!sdsSection2Label.toxic)"
          />
          <p class="content-item-title">ドクロ</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/exclamation.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.exclamation)}`"
            :height="height"
            :width="width"
            @click="updateExclamation(!sdsSection2Label.exclamation)"
          />
          <p class="content-item-title">感嘆符</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/health.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.health)}`"
            :height="height"
            :width="width"
            @click="updateHealth(!sdsSection2Label.health)"
          />
          <p class="content-item-title">健康有害性</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/environment.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(sdsSection2Label.environment)}`"
            :height="height"
            :width="width"
            @click="updateEnvironment(!sdsSection2Label.environment)"
          />
          <p class="content-item-title">環境</p>
        </v-col>
      </v-row>
    </v-container>
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="content-item-title col-4">注意喚起語</td>
          <td>
            <v-combobox
              v-if="isEditing"
              :items="signalWordsList"
              :value="sdsSection2Label.signal_words"
              :rules="[hasNoNullTextArray, requiredSelection]"
              @change="updateSignalWords($event)"
              name="signalWords"
              chips
              label="注意喚起語"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            />
            <span v-else>
              {{ sdsSection2Label.signal_words }}
            </span>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref, PropType } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import { signalWordsList } from '@/lib/formItem';
import { requiredSelection, hasNoNullTextArray } from '@/lib/rule';

export interface SdsSection2Label {
  id: number;
  sds_id: string;
  sds_product_id: number;
  bomb: boolean;
  fire: boolean;
  fire_circle: boolean;
  gas: boolean;
  toxic: boolean;
  corrosion: boolean;
  exclamation: boolean;
  health: boolean;
  environment: boolean;
  signal_words: string;
  created_at: string;
  updated_at: string;
  deleted_at: string | null;
}

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  sdsSection2Label: {
    type: Object as PropType<SdsSection2Label>,
    required: true,
  },
});

const form = ref<any | null>(null);
const isValid = ref<boolean>(false);

const aspectRatio: number = 1 / 1;
const height: number = 100;
const width: number = 100;
const opacity = (value: boolean): number => {
  return value ? 1 : 0.1;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:sdsSection2Label', data: SdsSection2Label): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateBomb = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.bomb = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateFire = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.fire = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateFireCircle = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.fire_circle = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateGas = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.gas = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateToxic = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.toxic = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateCorrosion = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.corrosion = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateExclamation = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.exclamation = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateHealth = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.health = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateEnvironment = (e: boolean) => {
  const updatedData = { ...props.sdsSection2Label };
  updatedData.environment = e;

  if (props.isEditing) emits('update:sdsSection2Label', updatedData);
};

const updateSignalWords = (e: string | FormItem) => {
  const updatedData = { ...props.sdsSection2Label };

  if (typeof e == 'string') {
    updatedData.signal_words = e;
    emits('update:sdsSection2Label', updatedData);
  } else if (e?.text) {
    updatedData.signal_words = e.text;
    emits('update:sdsSection2Label', updatedData);
  } else {
    updatedData.signal_words = '';
    emits('update:sdsSection2Label', updatedData);
  }
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
