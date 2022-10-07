export enum PlanId {
  FREE = 0,
  STARTER = 1000,
  BUSINESS = 2000,
  ENTERPRISE = 3000,
}

export class MaximumUpload {
  private static readonly _values: MaximumUpload[] = [];

  static readonly FREE = new MaximumUpload(0, 10, '10件');
  static readonly STARTER = new MaximumUpload(1000, 1000, '1,000件');
  static readonly BUSINESS = new MaximumUpload(2000, 4000, '4,000件');
  static readonly ENTERPRISE = new MaximumUpload(3000, Infinity, '上限なし');

  private constructor(
    readonly planId: PlanId,
    readonly value: number,
    readonly text: string
  ) {
    MaximumUpload._values.push(this);
  }

  static fromPlanId(value: PlanId): MaximumUpload {
    const res = MaximumUpload._values.find((x) => x.planId === value);
    if (res) {
      return res;
    } else {
      return MaximumUpload.FREE;
    }
  }

  static values(): MaximumUpload[] {
    return MaximumUpload._values;
  }
}
