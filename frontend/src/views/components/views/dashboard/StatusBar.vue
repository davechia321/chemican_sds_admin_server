<template>
  <div class="">
    <div class="status-bar wrap-container d-flex align-center">
      <v-chip label class="status"
        ><span class="accent-font">{{ plan.text }}</span
        >を利用中</v-chip
      >
      <v-spacer></v-spacer>
      <v-chip label class="status">
        登録SDS件数
        <span class="pl-3 accent-font">
          {{ store.state.main.company.uploaded_file_number.toLocaleString() }}
          /
          {{ plan.maxUploadText }}件
        </span>
      </v-chip>
    </div>

    <!-- <div class="global-message-container wrap-container d-flex align-center">
      <div class="global-message">2022/6/5 システムメンテナンスのお知らせ</div>
    </div> -->
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue';

import { store } from '@/store/index';
import { PlanId } from '@/lib/enum';

const plan = computed((): PlanId => {
  return PlanId.fromPlanId(store.state.main.company.plan_id);
});
</script>
