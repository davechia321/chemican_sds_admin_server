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
          {{ total }}件（データ化完了 {{ done }}件） /
          {{ plan.maxUploadText }}
        </span>
      </v-chip>
    </div>

    <!-- <div class="global-message-container wrap-container d-flex align-center">
      <div class="global-message">2022/6/5 システムメンテナンスのお知らせ</div>
    </div> -->
  </div>
</template>

<script setup lang="ts">
import { computed, onMounted, ref } from 'vue';
import { dispatchGetCompanySdsesCount } from '@/store/main/actionsMain';
import { PlanId, StatusId } from '@/lib/enum';
import { store } from '@/store/index';

const total = ref(0);
const done = ref(0);
const keywordList = ref<Array<string>>([]);
const uploadingToCompletedStatusIdList = ref<Array<number>>([
  ...StatusId.uploadingToCompletedValues(),
]);
const secondCheckDoneToCompletedStatusIdList = ref<Array<number>>([
  ...StatusId.secondCheckDoneToCompletedValues(),
]);

const plan = computed((): PlanId => {
  return PlanId.fromPlanId(store.state.main.company.plan_id);
});

const fetchCompanySdsesCountWithAll = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
    keywordList: keywordList.value,
    statusIdList: uploadingToCompletedStatusIdList.value,
  });
  if (res) {
    total.value = res.data.total;
  }
};

const fetchCompanySdsesCountWithDone = async (): Promise<void> => {
  const res = await dispatchGetCompanySdsesCount(store, {
    companyId: store.state.main.company.uuid,
    keywordList: keywordList.value,
    statusIdList: secondCheckDoneToCompletedStatusIdList.value,
  });
  if (res) {
    done.value = res.data.total;
  }
};

onMounted(() => {
  fetchCompanySdsesCountWithAll();
  fetchCompanySdsesCountWithDone();
});
</script>
