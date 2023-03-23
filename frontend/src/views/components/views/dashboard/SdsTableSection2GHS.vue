<template>
  <v-form
    class="sds-table-section2"
    v-model="isValid"
    @input="updateIsValid"
    ref="form"
  >
    <v-simple-table class="pl-5 pr-5 pb-5">
      <tbody>
        <tr>
          <td class="content-item-title col-4">爆弾の爆発</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="bomb"
              @change="updateBomb($event)"
              name="bomb"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/bomb.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(bomb)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">炎</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="fire"
              @change="updateFire($event)"
              name="fire"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/fire.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(fire)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">円上の炎</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="fireCircle"
              @change="updateFireCircle($event)"
              name="fireCircle"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/fire_circle.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(fireCircle)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">ガスボンベ</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="gas"
              @change="updateGas($event)"
              name="gas"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/gas.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(gas)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">腐食性</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="corrosion"
              @change="updateCorrosion($event)"
              name="corrosion"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/corrosion.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(corrosion)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">ドクロ</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="toxic"
              @change="updateToxic($event)"
              name="toxic"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/toxic.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(toxic)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">感嘆符</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="exclamation"
              @change="updateExclamation($event)"
              name="exclamation"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/exclamation.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(exclamation)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">健康有害性</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="health"
              @change="updateHealth($event)"
              name="health"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/health.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(health)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
        <tr>
          <td class="content-item-title col-4">環境</td>
          <td>
            <v-checkbox
              v-if="isEditing"
              :input-value="environment"
              @change="updateEnvironment($event)"
              name="environment"
              :true-value="trueValue"
              :false-value="falseValue"
            />
            <v-img
              src="/img/ghs/environment.png"
              :aspect-ratio="aspectRatio"
              :style="`opacity: ${opacity(environment)}`"
              :height="height"
              :width="width"
            />
          </td>
        </tr>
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

defineProps({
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
const falseValue: boolean = false;
const trueValue: boolean = true;
const aspectRatio: number = 1 / 1;
const height: number = 100;
const width: number = 100;
const opacity = (value: boolean): number => {
  return value ? 1 : 0.1;
};

const emits = defineEmits<{
  (e: 'update:isValid', data: boolean): void;
  (e: 'update:bomb', data: Object): void;
  (e: 'update:fire', data: Object): void;
  (e: 'update:fireCircle', data: Object): void;
  (e: 'update:gas', data: Object): void;
  (e: 'update:toxic', data: Object): void;
  (e: 'update:corrosion', data: Object): void;
  (e: 'update:exclamation', data: Object): void;
  (e: 'update:health', data: Object): void;
  (e: 'update:environment', data: Object): void;
  (e: 'update:signalWords', data: string): void;
}>();

const updateIsValid = (e: boolean) => {
  emits('update:isValid', e);
};

const updateBomb = (e: boolean) => {
  emits('update:bomb', e);
};

const updateFire = (e: boolean) => {
  emits('update:fire', e);
};

const updateFireCircle = (e: boolean) => {
  emits('update:fireCircle', e);
};

const updateGas = (e: boolean) => {
  emits('update:gas', e);
};

const updateToxic = (e: boolean) => {
  emits('update:toxic', e);
};

const updateCorrosion = (e: boolean) => {
  emits('update:corrosion', e);
};

const updateExclamation = (e: boolean) => {
  emits('update:exclamation', e);
};

const updateHealth = (e: boolean) => {
  emits('update:health', e);
};

const updateEnvironment = (e: boolean) => {
  emits('update:environment', e);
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
