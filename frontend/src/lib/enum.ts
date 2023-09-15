export class PlanId {
  private static readonly _values: PlanId[] = [];

  static readonly FREE = new PlanId(0, 'フリープラン', '無料', 10, '10件');
  static readonly STARTER = new PlanId(
    1000,
    'スタータープラン',
    '40,000円',
    1000,
    '1,000件'
  );
  static readonly GROWTH = new PlanId(
    2000,
    'グロースプラン',
    '40,000円',
    4000,
    '4,000件'
  );
  static readonly BUSINESS = new PlanId(
    3000,
    'ビジネスプラン',
    '100,000円',
    10000,
    '10,000件'
  );
  static readonly ENTERPRISE = new PlanId(
    4000,
    'エンタープライズプラン',
    'お問い合わせください',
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

  static readonly DEFAULT = new StatusId(0, '', '');
  static readonly UPLOADING = new StatusId(10000, '分析前', 'アップロード中');
  static readonly ASSORT = new StatusId(15000, '分析前', '再仕分け中');
  static readonly ASSORT_DONE = new StatusId(
    20000,
    '分析前',
    '仕分け完了・1次入力前'
  );
  static readonly FIRST_CHECK_PROCESSING = new StatusId(
    30000,
    '分析中(削除不可)',
    '1次入力中'
  );
  static readonly FIRST_CHECK_DONE = new StatusId(
    40000,
    '分析中(削除不可)',
    '1次入力完了・2次入力前'
  );
  static readonly SECOND_CHECK_PROCESSING = new StatusId(
    50000,
    '分析中(削除不可)',
    '2次入力中'
  );
  static readonly SECOND_CHECK_DONE = new StatusId(
    60000,
    '分析完了',
    '2次入力完了'
  );
  static readonly PROCESSED = new StatusId(70000, '編集中', 'ユーザー編集中');
  static readonly COMPLETED = new StatusId(80000, '完了', '完了');
  static readonly ERROR = new StatusId(90000, '分析不可', '分析不可');

  private constructor(
    readonly value: number,
    readonly text: string,
    readonly adminText: string
  ) {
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

  static values(): Array<number> {
    return StatusId._values.map((x) => x.value);
  }

  static uploadingToCompletedValues(): Array<number> {
    return [
      StatusId.UPLOADING.value,
      StatusId.ASSORT.value,
      StatusId.ASSORT_DONE.value,
      StatusId.FIRST_CHECK_PROCESSING.value,
      StatusId.FIRST_CHECK_DONE.value,
      StatusId.SECOND_CHECK_PROCESSING.value,
      StatusId.SECOND_CHECK_DONE.value,
      StatusId.PROCESSED.value,
      StatusId.COMPLETED.value,
    ];
  }

  static secondCheckDoneToCompletedValues(): Array<number> {
    return [
      StatusId.SECOND_CHECK_DONE.value,
      StatusId.PROCESSED.value,
      StatusId.COMPLETED.value,
    ];
  }
}

export class RoleId {
  private static readonly _values: RoleId[] = [];

  static readonly DEFAULT = new RoleId(0, 'ユーザー');
  static readonly ASSISTANT = new RoleId(6000000, 'アルバイト');
  static readonly SUPERVISOR = new RoleId(7000000, '監督者');
  static readonly MANAGER = new RoleId(8000000, '仕分者');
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

export class LanguageId {
  private static readonly _values: LanguageId[] = [];

  static readonly JAPANESE = new LanguageId(44, '日本語');
  static readonly ENGLISH = new LanguageId(16, '英語');
  static readonly OTHER = new LanguageId(999, 'その他');

  private constructor(readonly value: number, readonly text: string) {
    LanguageId._values.push(this);
  }

  static fromLanguageId(value: number): LanguageId {
    const res = LanguageId._values.find((x) => x.value === value);
    if (res) {
      return res;
    } else {
      return LanguageId.OTHER;
    }
  }

  static values(): LanguageId[] {
    return LanguageId._values;
  }
}
