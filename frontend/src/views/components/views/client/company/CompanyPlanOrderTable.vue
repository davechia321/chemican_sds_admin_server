<template>
  <v-simple-table class="table-content" dense>
    <tbody>
      <tr>
        <td><b>プラン名</b></td>
        <td>{{ PlanId.fromPlanId(planId).text }}</td>
      </tr>

      <tr style="background-color: #f7f8f9">
        <td><b>月額利用料</b></td>
        <td>{{ PlanId.fromPlanId(planId).price }}</td>
      </tr>

      <tr>
        <td><b>契約期間</b></td>
        <td>
          <!-- アップグレードは即時反映 -->
          <span v-if="planId >= company.plan_id">
            {{ formatToDateTime(subscribedAt) }}　から　{{
              formatToDateTime(renewedAt)
            }}　まで
          </span>

          <!-- ダウングレードは現在の契機満了時から -->
          <span v-else>
            {{ formatToDateTime(renewedAt) }}以降フリープランに自動変更
          </span>
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script lang="ts">
import { Component, Vue, Prop } from 'vue-property-decorator';
import { DateTime } from 'luxon';

import { readCompany } from '@/store/main/getters';
import { PlanId } from '@/lib/enum';

@Component
export default class CompanyTable extends Vue {
  @Prop({ type: String, default: '2022-10-03T06:40:48.580289' })
  public subscribedAt!: string;
  @Prop({ type: String, default: '2023-10-04T06:40:48.580289' })
  public renewedAt!: string;
  @Prop({ type: Number, default: PlanId.FREE.value })
  public planId!: number;

  public PlanId = PlanId;
  public company = readCompany(this.$store);

  public formatToDateTime = (dateTime: string): string => {
    return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日');
  };
}
</script>
