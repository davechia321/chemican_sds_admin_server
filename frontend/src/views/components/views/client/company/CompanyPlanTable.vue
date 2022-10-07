<template>
  <v-simple-table class="table-content" dense>
    <tbody>
      <tr>
        <td><b>プラン名</b></td>
        <td>{{ getPlan.text }}</td>
      </tr>

      <tr style="background-color: #f7f8f9">
        <td><b>アップロード上限</b></td>
        <td>{{ maxScanAmount }}</td>
      </tr>

      <tr>
        <td>　うち現在のアップロード数</td>
        <td>{{ currentScanAmount }}件</td>
      </tr>

      <tr style="background-color: #f7f8f9">
        <td><b>月額利用料</b></td>
        <td>{{ getPlan.price }}</td>
      </tr>

      <tr>
        <td><b>契約期間</b></td>
        <td>
          {{ formatToDateTime(subscribedAt) }}　から　{{
            formatToDateTime(renewedAt)
          }}　まで
        </td>
      </tr>

      <tr style="background-color: #f7f8f9" v-if="showAutoRenewal">
        <td>　契約の自動更新</td>
        <td>
          この契約は、毎年 {{ formatToDate(renewedAt) }}
          前後に自動更新されます。料金は自動更新時に自動的に請求されます　
          <v-switch
            style="display: inline-block"
            dense
            v-model="isAutoRenew"
            inset
            :label="`自動更新${isAutoRenew ? 'オン' : 'オフ'}`"
          />
        </td>
      </tr>
    </tbody>
  </v-simple-table>
</template>

<script lang="ts">
import { Component, Vue, Prop } from 'vue-property-decorator';
import { DateTime } from 'luxon';

import { PlanId } from '@/lib/enum';
import { prices } from '@/lib/formItem';

@Component
export default class CompanyTable extends Vue {
  @Prop({ type: Boolean })
  public isAutoRenew!: boolean;
  @Prop({ type: Boolean })
  public showAutoRenewal!: boolean;
  @Prop({ type: String, default: '2022-10-03T06:40:48.580289' })
  public subscribedAt!: string;
  @Prop({ type: String, default: '2023-10-04T06:40:48.580289' })
  public renewedAt!: string;
  @Prop({ type: String, default: '10件' })
  public maxScanAmount!: string;
  @Prop({ type: Number, default: 5 })
  public currentScanAmount!: number;
  @Prop({ type: Number, default: PlanId.FREE })
  public planId!: number;

  public formatToDateTime = (dateTime: string): string => {
    return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日 HH:mm');
  };

  public formatToDate = (dateTime: string): string => {
    return DateTime.fromISO(dateTime).toFormat('MM月dd日');
  };

  get getPlan() {
    const plan = prices.find((x) => x.value == this.planId);
    return (
      plan ?? {
        value: PlanId.FREE,
        text: '無料プラン',
        disabled: true,
        price: '無料',
      }
    );
  }
}
</script>
