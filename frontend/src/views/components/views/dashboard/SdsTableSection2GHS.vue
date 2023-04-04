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
            :style="`opacity: ${opacity(bomb)}`"
            :height="height"
            :width="width"
            @click="updateBomb(!bomb)"
          />
          <p class="content-item-title">爆弾の爆発</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/fire.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(fire)}`"
            :height="height"
            :width="width"
            @click="updateFire(!fire)"
          />
          <p class="content-item-title">炎</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/fire_circle.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(fireCircle)}`"
            :height="height"
            :width="width"
            @click="updateFireCircle(!fireCircle)"
          />
          <p class="content-item-title">円上の炎</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/gas.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(gas)}`"
            :height="height"
            :width="width"
            @click="updateGas(!gas)"
          />
          <p class="content-item-title">ガスボンベ</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/corrosion.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(corrosion)}`"
            :height="height"
            :width="width"
            @click="updateCorrosion(!corrosion)"
          />
          <p class="content-item-title">腐食性</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/toxic.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(toxic)}`"
            :height="height"
            :width="width"
            @click="updateToxic(!toxic)"
          />
          <p class="content-item-title">ドクロ</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/exclamation.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(exclamation)}`"
            :height="height"
            :width="width"
            @click="updateExclamation(!exclamation)"
          />
          <p class="content-item-title">感嘆符</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/health.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(health)}`"
            :height="height"
            :width="width"
            @click="updateHealth(!health)"
          />
          <p class="content-item-title">健康有害性</p>
        </v-col>
        <v-col class="ml-1 mr-1 text-center" sm="2" md="2">
          <v-img
            src="/img/ghs/environment.png"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(environment)}`"
            :height="height"
            :width="width"
            @click="updateEnvironment(!environment)"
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
              :value="signalWords"
              :rules="[requiredSelection]"
              @change="updateSignalWords($event)"
              name="signalWords"
              chips
              label="注意喚起語"
              hint="選択肢の中から選択または文字入力のどちらかを選んでEnterキーを押してください"
            />
            <span v-else>
              {{ signalWords }}
            </span>
          </td>
        </tr>
      </tbody>
    </v-simple-table>
  </v-form>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue';

import { FormItem } from '@/interfaces/lib/model';
import { signalWordsList } from '@/lib/formItem';
import { requiredSelection } from '@/lib/rule';

const props = defineProps({
  isEditing: {
    type: Boolean,
    default: false,
  },
  bomb: { type: Boolean, default: false },
  fire: { type: Boolean, default: false },
  fireCircle: { type: Boolean, default: false },
  gas: { type: Boolean, default: false },
  toxic: { type: Boolean, default: false },
  corrosion: { type: Boolean, default: false },
  exclamation: { type: Boolean, default: false },
  health: { type: Boolean, default: false },
  environment: { type: Boolean, default: false },
  signalWords: { type: String, default: false },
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
  (e: 'update:bomb', data: boolean): void;
  (e: 'update:fire', data: boolean): void;
  (e: 'update:fireCircle', data: boolean): void;
  (e: 'update:gas', data: boolean): void;
  (e: 'update:toxic', data: boolean): void;
  (e: 'update:corrosion', data: boolean): void;
  (e: 'update:exclamation', data: boolean): void;
  (e: 'update:health', data: boolean): void;
  (e: 'update:environment', data: boolean): void;
  (e: 'update:signalWords', data: string): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateBomb = (e: boolean) => {
  if (props.isEditing) emits('update:bomb', e);
};

const updateFire = (e: boolean) => {
  if (props.isEditing) emits('update:fire', e);
};

const updateFireCircle = (e: boolean) => {
  if (props.isEditing) emits('update:fireCircle', e);
};

const updateGas = (e: boolean) => {
  if (props.isEditing) emits('update:gas', e);
};

const updateToxic = (e: boolean) => {
  if (props.isEditing) emits('update:toxic', e);
};

const updateCorrosion = (e: boolean) => {
  if (props.isEditing) emits('update:corrosion', e);
};

const updateExclamation = (e: boolean) => {
  if (props.isEditing) emits('update:exclamation', e);
};

const updateHealth = (e: boolean) => {
  if (props.isEditing) emits('update:health', e);
};

const updateEnvironment = (e: boolean) => {
  if (props.isEditing) emits('update:environment', e);
};

const updateSignalWords = (e: string | FormItem) => {
  if (typeof e == 'string') {
    emits('update:signalWords', e);
  } else if (e?.text) {
    emits('update:signalWords', e.text);
  } else {
    emits('update:signalWords', '');
  }
};

onMounted((): void => {
  if (form.value) {
    form.value.validate();
  }
});
</script>
