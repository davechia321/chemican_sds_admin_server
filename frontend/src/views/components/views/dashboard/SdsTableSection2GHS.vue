<template>
  <v-simple-table class="pl-5 pr-5 pb-5">
    <tbody>
      <tr v-for="(value, key) in data">
        <td class="content-item-title col-4" v-if="key == 'bomb'">
          爆弾の爆発
        </td>
        <td class="content-item-title col-4" v-else-if="key == 'fire'">炎</td>
        <td class="content-item-title col-4" v-else-if="key == 'fire_circle'">
          円上の炎
        </td>
        <td class="content-item-title col-4" v-else-if="key == 'gas'">
          ガスボンベ
        </td>
        <td class="content-item-title col-4" v-else-if="key == 'corrosion'">
          腐食性
        </td>
        <td class="content-item-title col-4" v-else-if="key == 'toxic'">
          ドクロ
        </td>
        <td class="content-item-title col-4" v-else-if="key == 'exclamation'">
          感嘆符
        </td>
        <td class="content-item-title col-4" v-else-if="key == 'health'">
          健康有害性
        </td>
        <td class="content-item-title col-4" v-else-if="key == 'environment'">
          環境
        </td>
        <td>
          <v-checkbox
            v-if="isEditing && key == 'bomb'"
            :input-value="value.text"
            @change="updateBomb($event)"
            name="bomb"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-checkbox
            v-if="isEditing && key == 'fire'"
            :input-value="value.text"
            @change="updateFire($event)"
            name="fire"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-checkbox
            v-if="isEditing && key == 'fire_circle'"
            :input-value="value.text"
            @change="updateFireCircle($event)"
            name="fireCircle"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-checkbox
            v-if="isEditing && key == 'gas'"
            :input-value="value.text"
            @change="updateGas($event)"
            name="gas"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-checkbox
            v-if="isEditing && key == 'corrosion'"
            :input-value="value.text"
            @change="updateCorrosion($event)"
            name="corrosion"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-checkbox
            v-if="isEditing && key == 'toxic'"
            :input-value="value.text"
            @change="updateToxic($event)"
            name="toxic"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-checkbox
            v-if="isEditing && key == 'exclamation'"
            :input-value="value.text"
            @change="updateExclamation($event)"
            name="exclamation"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-checkbox
            v-if="isEditing && key == 'health'"
            :input-value="value.text"
            @change="updateHealth($event)"
            name="health"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-checkbox
            v-if="isEditing && key == 'environment'"
            :input-value="value.text"
            @change="updateEnvironment($event)"
            name="environment"
            :true-value="trueValue"
            :false-value="falseValue"
          />
          <v-img
            :src="`/img/ghs/${key}.png`"
            :aspect-ratio="aspectRatio"
            :style="`opacity: ${opacity(value.text)}`"
            :height="height"
            :width="width"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script setup lang="ts">
export interface SdsDataDetail {
  text: string;
  section: number;
  page: number;
  bbox: Array<number>;
}

defineProps({
  data: {
    type: Object,
    required: true,
  },
  isEditing: {
    type: Boolean,
    default: false,
  },
});

const falseValue: string = '0';
const trueValue: string = '1';
const aspectRatio: number = 1 / 1;
const height: number = 100;
const width: number = 100;
const opacity = (value: string): number => {
  return value == '1' ? 1 : 0.1;
};

const emits = defineEmits<{
  (e: 'update:bomb', data: Object): void;
  (e: 'update:fire', data: Object): void;
  (e: 'update:fireCircle', data: Object): void;
  (e: 'update:gas', data: Object): void;
  (e: 'update:toxic', data: Object): void;
  (e: 'update:corrosion', data: Object): void;
  (e: 'update:exclamation', data: Object): void;
  (e: 'update:health', data: Object): void;
  (e: 'update:environment', data: Object): void;
}>();

const updateBomb = (e: string) => {
  emits('update:bomb', e);
};

const updateFire = (e: string) => {
  emits('update:fire', e);
};

const updateFireCircle = (e: string) => {
  emits('update:fireCircle', e);
};

const updateGas = (e: string) => {
  emits('update:gas', e);
};

const updateToxic = (e: string) => {
  emits('update:toxic', e);
};

const updateCorrosion = (e: string) => {
  emits('update:corrosion', e);
};

const updateExclamation = (e: string) => {
  emits('update:exclamation', e);
};

const updateHealth = (e: string) => {
  emits('update:health', e);
};

const updateEnvironment = (e: string) => {
  emits('update:environment', e);
};
</script>
