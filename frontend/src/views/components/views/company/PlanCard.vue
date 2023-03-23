<template>
  <v-card height="100%" outlined>
    <v-card-text>
      <div class="text-left" v-if="isCurrentPlan">
        <v-chip x-small color="#C4CCF8">Now</v-chip>
      </div>

      <div
        class="text-h6 text-left font-weight-bold"
        :class="isPrimaryColor ? 'primary--text' : ''"
      >
        {{ PlanId.fromPlanId(planId).text }}
      </div>
      <div
        class="text-body2 text-left"
        :class="isPrimaryColor ? 'primary--text' : ''"
      >
        {{ planDescription }}
      </div>
      <br />
      <div class="text-left" :class="isPrimaryColor ? 'primary--text' : ''">
        <span class="text-h4 text-left font-weight-medium">{{
          PlanId.fromPlanId(planId).price
        }}</span
        ><span v-if="planId >= PlanId.STARTER.value">/月</span>
      </div>
      <br />
      <slot name="button">
        <BaseButtonSubmit
          v-if="isUpgradable"
          class="px-2"
          text="今すぐアップグレード"
          @click="selectPlan(planId)"
        />
        <v-btn v-if="isCurrentPlan" outlined color="primary" disabled>
          現在のプラン
        </v-btn>
        <BaseButtonSubmit
          v-if="isDowngradable"
          class="px-2"
          text="このプランへダウングレード"
          @click="selectPlan(planId)"
        />
      </slot>
      <v-flex class="my-5">
        <v-row class="d-flex justify-center" no-gutters>
          <v-col cols="2" justify="start" class="d-flex align-center">
            <v-icon large color="primary lighten-3">mdi-check-circle</v-icon>
          </v-col>
          <v-col cols="10" align="left">
            <div
              class="text-body1 text-left"
              :class="isPrimaryColor ? 'primary--text' : ''"
            >
              SDSアップロード上限件数<br />
              <span v-if="planId <= PlanId.BUSINESS.value">計</span>
              <span class="text-h4">{{
                PlanId.fromPlanId(planId).maxUploadText
              }}</span>
            </div>
          </v-col>
        </v-row>
        <v-row class="d-flex justify-center">
          <v-col
            cols="2"
            align="center"
            justify="center"
            class="d-flex align-center"
          >
            <v-icon large color="primary lighten-3">mdi-check-circle</v-icon>
          </v-col>
          <v-col cols="10" align="left">
            <div
              class="text-body1 text-left"
              :class="isPrimaryColor ? 'primary--text' : ''"
            >
              ご利用可能ユーザー数<br />
              <span class="text-h4">上限なし</span>
            </div>
          </v-col>
        </v-row>
        <v-row class="d-flex justify-center">
          <v-col
            cols="2"
            align="center"
            justify="center"
            class="d-flex align-center"
          >
            <v-icon large color="primary lighten-3">mdi-check-circle</v-icon>
          </v-col>
          <v-col cols="10" align="left">
            <div
              class="text-body1 text-left"
              :class="isPrimaryColor ? 'primary--text' : ''"
            >
              SDSの期限管理<br />
              <span class="text-h4">あり</span>
            </div>
          </v-col>
        </v-row>
      </v-flex>
      <div
        class="text-body1 text-left"
        :class="isPrimaryColor ? 'primary--text' : ''"
      >
        {{ note }}
      </div>
    </v-card-text>
  </v-card>
</template>

<script setup lang="ts">
import { onMounted, ref, watch } from 'vue';

import { PlanId } from '@/lib/enum';
import BaseButtonSubmit from '@/views/components/base/BaseButtonSubmit.vue';
const props = defineProps({
  planId: {
    type: Number,
    default: PlanId.FREE.value,
    required: true,
  },
  planDescription: {
    type: String,
    default: '',
    required: true,
  },
  note: {
    type: String,
    default: '',
    required: true,
  },
  isUpgradable: {
    type: Boolean,
    default: false,
    required: false,
  },
  isCurrentPlan: {
    type: Boolean,
    default: false,
    required: false,
  },
  isDowngradable: {
    type: Boolean,
    default: false,
    required: false,
  },
  isPrimaryColor: {
    type: Boolean,
    default: false,
    required: false,
  },
});

const emits = defineEmits<{
  (e: 'selectPlan', planId: number): void;
}>();

const selectPlan = (planId: number): void => {
  emits('selectPlan', planId);
};
</script>
