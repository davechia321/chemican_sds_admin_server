export class PlanId {
  private static readonly _values: PlanId[] = [];

  static readonly FREE = new PlanId(0, 'フリープラン', '無料', 10, '10件');
  static readonly STARTER = new PlanId(
    1000,
    'スタータープラン',
    '15,000円',
    1000,
    '1,000件'
  );
  static readonly BUSINESS = new PlanId(
    2000,
    'ビジネスプラン',
    '40,000円',
    4000,
    '4,000件'
  );
  static readonly ENTERPRISE = new PlanId(
    3000,
    'エンタープライズプラン',
    '100,000円',
    Infinity,
    '上限なし'
  );

  private constructor(
    readonly value: number,
    readonly text: string,
    readonly price: string,
    readonly maxUpload: number,
    readonly maxUploadText: string
  ) {
    PlanId._values.push(this);
  }

  static fromPlanId(value: number): PlanId {
    const res = PlanId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return PlanId.FREE;
    }
  }

  static values(): PlanId[] {
    return PlanId._values;
  }
}
