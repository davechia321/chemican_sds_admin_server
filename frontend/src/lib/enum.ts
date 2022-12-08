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

export class StatusId {
  private static readonly _values: StatusId[] = [];

  static readonly DEFAULT = new StatusId(0, '');
  static readonly PROCESSING = new StatusId(10000, '処理中');
  static readonly ANALIZED = new StatusId(20000, '分析完了');
  static readonly ASSISTANT_CHECKING = new StatusId(30000, '補正中');
  static readonly PROCESSED = new StatusId(40000, '処理完了');
  static readonly COMPLETED = new StatusId(50000, '完了');
  static readonly ERROR = new StatusId(90000, 'エラー発生');

  private constructor(readonly value: number, readonly text: string) {
    StatusId._values.push(this);
  }

  static fromStatusId(value: number): StatusId {
    const res = StatusId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return StatusId.DEFAULT;
    }
  }

  static values(): StatusId[] {
    return StatusId._values;
  }
}

export class AdminStatusId {
  private static readonly _values: AdminStatusId[] = [];

  static readonly DEFAULT = new AdminStatusId(0, '');
  static readonly PROCESSING = new AdminStatusId(10000, '');
  static readonly ANALIZED = new AdminStatusId(20000, '開始前');
  static readonly ASSISTANT_CHECKING = new AdminStatusId(30000, '作業中');
  static readonly PROCESSED = new AdminStatusId(40000, '完了');
  static readonly COMPLETED = new AdminStatusId(50000, '');
  static readonly ERROR = new AdminStatusId(90000, 'エラー発生');

  private constructor(readonly value: number, readonly text: string) {
    AdminStatusId._values.push(this);
  }

  static fromStatusId(value: number): AdminStatusId {
    const res = AdminStatusId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return AdminStatusId.DEFAULT;
    }
  }

  static values(): AdminStatusId[] {
    return AdminStatusId._values;
  }
}

export class RoleId {
  private static readonly _values: RoleId[] = [];

  static readonly DEFAULT = new RoleId(0, '');
  static readonly ASSISTANT = new RoleId(7000000, 'アルバイト');
  static readonly ADMIN = new RoleId(9000000, '管理者');

  private constructor(readonly value: number, readonly text: string) {
    RoleId._values.push(this);
  }

  static fromRoleId(value: number): RoleId {
    const res = RoleId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return RoleId.DEFAULT;
    }
  }

  static values(): RoleId[] {
    return RoleId._values;
  }
}
