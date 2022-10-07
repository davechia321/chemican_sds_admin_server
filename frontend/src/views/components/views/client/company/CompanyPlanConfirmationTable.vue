<template>
  <v-simple-table class="table-content" dense>
    <tbody>
      <tr>
        <td><b>プラン名</b></td>
        <td>{{ getPlan.text }}</td>
      </tr>

      <tr style="background-color: #f7f8f9">
        <td><b>月額利用料</b></td>
        <td>
          {{ getPlan.price }}<span v-if="planId != PlanId.FREE">(税別)</span>
        </td>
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
            {{ formatToDateTime(renewedAt) }} 以降フリープランに自動変更
          </span>
        </td>
      </tr>

      <tr style="background-color: #f7f8f9">
        <td><b>契約形態</b></td>
        <td>
          年間契約(自動更新)　{{ formatToDateTime(renewedAt) }}
          に契約は自動更新されます。
        </td>
      </tr>

      <tr>
        <td><b>お支払い方法</b></td>
        <td>
          クレジットカード払い 1ヶ月毎払い　{{ creditBrand }}　下4桁-{{
            creditLastDigit
          }}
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
import { prices } from '@/lib/formItem';

@Component
export default class CompanyTable extends Vue {
  @Prop({ type: String, default: 'xxxx' })
  public creditLastDigit!: string;
  @Prop({ type: String, default: 'visa' })
  public creditBrand!: string;
  @Prop({ type: String, default: '2022-10-03T06:40:48.580289' })
  public subscribedAt!: string;
  @Prop({ type: String, default: '2023-10-04T06:40:48.580289' })
  public renewedAt!: string;
  @Prop({ type: Number, default: PlanId.FREE })
  public planId!: number;

  public PlanId = PlanId;
  public company = readCompany(this.$store);

  public formatToDateTime = (dateTime: string): string => {
    return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日');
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
