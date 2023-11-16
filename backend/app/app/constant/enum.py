from enum import IntEnum
from typing import List

from app.core.config import settings


class PlanId(IntEnum):
    FREE = 0
    STARTER = 1000
    GROWTH = 2000
    BUSINESS = 3000
    ENTERPRISE = 4000

    def to_price_id(self):
        if self is self.FREE:
            return settings.STRIPE_PRICE_FREE
        if self is self.STARTER:
            return settings.STRIPE_PRICE_STARTER
        if self is self.GROWTH:
            return settings.STRIPE_PRICE_GROWTH
        if self is self.BUSINESS:
            return settings.STRIPE_PRICE_BUSINESS
        if self is self.ENTERPRISE:
            return settings.STRIPE_PRICE_ENTERPRISE

    @classmethod
    def from_price_id(cls, price_id):
        if price_id == settings.STRIPE_PRICE_FREE:
            return cls.FREE
        if price_id == settings.STRIPE_PRICE_STARTER:
            return cls.STARTER
        if price_id == settings.STRIPE_PRICE_GROWTH:
            return cls.GROWTH
        if price_id == settings.STRIPE_PRICE_BUSINESS:
            return cls.BUSINESS
        if price_id == settings.STRIPE_PRICE_ENTERPRISE:
            return cls.ENTERPRISE

    def to_max_upload(self):
        if self is self.FREE:
            return 10
        if self is self.STARTER:
            return 1000
        if self is self.GROWTH:
            return 4000
        if self is self.BUSINESS:
            return 10000
        if self is self.ENTERPRISE:
            # 上限無しを表したいが、JavascriptのInfinityがpythonには存在しないため、事実上無限の値を入力しておく
            return 1000000000
        return 10

    def to_string(self) -> str:
        if self is self.FREE:
            return "無料プラン"
        if self is self.STARTER:
            return "スタータープラン"
        if self is self.GROWTH:
            return "グロースプラン"
        if self is self.BUSINESS:
            return "ビジネスプラン"
        if self is self.ENTERPRISE:
            return "エンタープライズプラン"
        return ""

    def to_quotation(self) -> str:
        if self is self.FREE:
            return ""
        elif self is self.STARTER:
            return settings.QUOTATION_STARTER
        elif self is self.GROWTH:
            return settings.QUOTATION_GROWTH
        elif self is self.BUSINESS:
            return settings.QUOTATION_BUSINESS
        elif self is self.ENTERPRISE:
            return settings.QUOTATION_ENTERPRISE
        else:
            return ""


class StatusId(IntEnum):
    DEFAULT = 0
    UPLOADING = 10000
    ASSORT = 15000
    ASSORT_DONE = 20000
    FIRST_CHECK_PROCESSING = 30000
    FIRST_CHECK_DONE = 40000
    SECOND_CHECK_PROCESSING = 50000
    SECOND_CHECK_DONE = 60000
    PROCESSED = 70000
    COMPLETED = 80000
    ERROR = 90000

    @classmethod
    def to_list(cls) -> List[int]:
        return [
            cls.DEFAULT,
            cls.UPLOADING,
            cls.ASSORT,
            cls.ASSORT_DONE,
            cls.FIRST_CHECK_PROCESSING,
            cls.FIRST_CHECK_DONE,
            cls.SECOND_CHECK_PROCESSING,
            cls.SECOND_CHECK_DONE,
            cls.PROCESSED,
            cls.COMPLETED,
            cls.ERROR,
        ]

    def to_string(self) -> str:
        if self is self.DEFAULT:
            return ""
        if self is self.UPLOADING:
            return "分析前"
        if self is self.ASSORT:
            return "分析前"
        if self is self.ASSORT_DONE:
            return "分析中"
        if self is self.FIRST_CHECK_PROCESSING:
            return "分析中"
        if self is self.FIRST_CHECK_DONE:
            return "分析中"
        if self is self.SECOND_CHECK_PROCESSING:
            return "分析中"
        if self is self.SECOND_CHECK_DONE:
            return "分析完了"
        if self is self.PROCESSED:
            return "編集中"
        if self is self.COMPLETED:
            return "完了"
        if self is self.ERROR:
            return "分析不可"
        return ""

    def to_admin_string(self) -> str:
        if self is self.DEFAULT:
            return ""
        if self is self.UPLOADING:
            return "処理中"
        if self is self.ASSORT:
            return "再仕分け中"
        if self is self.ASSORT_DONE:
            return "仕分け完了・1次入力前"
        if self is self.FIRST_CHECK_PROCESSING:
            return "1次入力中"
        if self is self.FIRST_CHECK_DONE:
            return "1次入力完了・2次入力前"
        if self is self.SECOND_CHECK_PROCESSING:
            return "2次入力中"
        if self is self.SECOND_CHECK_DONE:
            return "2次入力完了"
        if self is self.PROCESSED:
            return "ユーザー編集中"
        if self is self.COMPLETED:
            return "完了"
        if self is self.ERROR:
            return "分析不可"
        return ""


class RoleId(IntEnum):
    DEFAULT = 0
    ASSISTANT = 6000000
    SUPERVISOR = 7000000
    MANAGER = 8000000
    ADMIN = 9000000


class LanguageId(IntEnum):
    AF = 0
    AM = 1
    AR = 2
    BG = 3
    BG_LATN = 4
    BN = 5
    BS = 6
    CA = 7
    CEB = 8
    CO = 9
    CS = 10
    CY = 11
    DA = 12
    DE = 13
    EL = 14
    EL_LATN = 15
    EN = 16
    EO = 17
    ES = 18
    ET = 19
    EU = 20
    FA = 21
    FI = 22
    FIL = 23
    FR = 24
    FY = 25
    GA = 26
    GD = 27
    GL = 28
    GU = 29
    HA = 30
    HAW = 31
    HI = 32
    HI_LATN = 33
    HMN = 34
    HR = 35
    HT = 36
    HU = 37
    HY = 38
    ID = 39
    IG = 40
    IS = 41
    IT = 42
    IW = 43
    JA = 44
    JA_LATN = 45
    JV = 46
    KA = 47
    KK = 48
    KM = 49
    KN = 50
    KO = 51
    KU = 52
    KY = 53
    LA = 54
    LB = 55
    LO = 56
    LT = 57
    LV = 58
    MG = 59
    MI = 60
    MK = 61
    ML = 62
    MN = 63
    MR = 64
    MS = 65
    MT = 66
    MY = 67
    NE = 68
    NL = 69
    NO = 70
    NY = 71
    PA = 72
    PL = 73
    PS = 74
    PT = 75
    RO = 76
    RU = 77
    RU_LATN = 78
    SD = 79
    SI = 80
    SK = 81
    SL = 82
    SM = 83
    SN = 84
    SO = 85
    SQ = 86
    SR = 87
    ST = 88
    SU = 89
    SV = 90
    SW = 91
    TA = 92
    TE = 93
    TG = 94
    TH = 95
    TR = 96
    UK = 97
    UR = 98
    UZ = 99
    VI = 100
    XH = 101
    YI = 102
    YO = 103
    ZH = 104
    ZH_LATN = 105
    ZU = 106
    OTHER = 999

    @classmethod
    def from_name(cls, name):
        if name == "af":
            return cls.AF
        elif name == "am":
            return cls.AM
        elif name == "ar":
            return cls.AR
        elif name == "bg":
            return cls.BG
        elif name == "bg-Latn":
            return cls.BG_LATN
        elif name == "bn":
            return cls.BN
        elif name == "bs":
            return cls.BS
        elif name == "ca":
            return cls.CA
        elif name == "ceb":
            return cls.CEB
        elif name == "co":
            return cls.CO
        elif name == "cs":
            return cls.CS
        elif name == "cy":
            return cls.CY
        elif name == "da":
            return cls.DA
        elif name == "de":
            return cls.DE
        elif name == "el":
            return cls.EL
        elif name == "el-Latn":
            return cls.EL_LATN
        elif name == "en":
            return cls.EN
        elif name == "eo":
            return cls.EO
        elif name == "es":
            return cls.ES
        elif name == "et":
            return cls.ET
        elif name == "eu":
            return cls.EU
        elif name == "fa":
            return cls.FA
        elif name == "fi":
            return cls.FI
        elif name == "fil":
            return cls.FIL
        elif name == "fr":
            return cls.FR
        elif name == "fy":
            return cls.FY
        elif name == "ga":
            return cls.GA
        elif name == "gd":
            return cls.GD
        elif name == "gl":
            return cls.GL
        elif name == "gu":
            return cls.GU
        elif name == "ha":
            return cls.HA
        elif name == "haw":
            return cls.HAW
        elif name == "hi":
            return cls.HI
        elif name == "hi-Latn":
            return cls.HI_LATN
        elif name == "hmn":
            return cls.HMN
        elif name == "hr":
            return cls.HR
        elif name == "ht":
            return cls.HT
        elif name == "hu":
            return cls.HU
        elif name == "hy":
            return cls.HY
        elif name == "id":
            return cls.ID
        elif name == "ig":
            return cls.IG
        elif name == "is":
            return cls.IS
        elif name == "it":
            return cls.IT
        elif name == "iw":
            return cls.IW
        elif name == "ja":
            return cls.JA
        elif name == "ja-Latn":
            return cls.JA_LATN
        elif name == "jv":
            return cls.JV
        elif name == "ka":
            return cls.KA
        elif name == "kk":
            return cls.KK
        elif name == "km":
            return cls.KM
        elif name == "kn":
            return cls.KN
        elif name == "ko":
            return cls.KO
        elif name == "ku":
            return cls.KU
        elif name == "ky":
            return cls.KY
        elif name == "la":
            return cls.LA
        elif name == "lb":
            return cls.LB
        elif name == "lo":
            return cls.LO
        elif name == "lt":
            return cls.LT
        elif name == "lv":
            return cls.LV
        elif name == "mg":
            return cls.MG
        elif name == "mi":
            return cls.MI
        elif name == "mk":
            return cls.MK
        elif name == "ml":
            return cls.ML
        elif name == "mn":
            return cls.MN
        elif name == "mr":
            return cls.MR
        elif name == "ms":
            return cls.MS
        elif name == "mt":
            return cls.MT
        elif name == "my":
            return cls.MY
        elif name == "ne":
            return cls.NE
        elif name == "nl":
            return cls.NL
        elif name == "no":
            return cls.NO
        elif name == "ny":
            return cls.NY
        elif name == "pa":
            return cls.PA
        elif name == "pl":
            return cls.PL
        elif name == "ps":
            return cls.PS
        elif name == "pt":
            return cls.PT
        elif name == "ro":
            return cls.RO
        elif name == "ru":
            return cls.RU
        elif name == "ru-Latn":
            return cls.RU_LATN
        elif name == "sd":
            return cls.SD
        elif name == "si":
            return cls.SI
        elif name == "sk":
            return cls.SK
        elif name == "sl":
            return cls.SL
        elif name == "sm":
            return cls.SM
        elif name == "sn":
            return cls.SN
        elif name == "so":
            return cls.SO
        elif name == "sq":
            return cls.SQ
        elif name == "sr":
            return cls.SR
        elif name == "st":
            return cls.ST
        elif name == "su":
            return cls.SU
        elif name == "sv":
            return cls.SV
        elif name == "sw":
            return cls.SW
        elif name == "ta":
            return cls.TA
        elif name == "te":
            return cls.TE
        elif name == "tg":
            return cls.TG
        elif name == "th":
            return cls.TH
        elif name == "tr":
            return cls.TR
        elif name == "uk":
            return cls.UK
        elif name == "ur":
            return cls.UR
        elif name == "uz":
            return cls.UZ
        elif name == "vi":
            return cls.VI
        elif name == "xh":
            return cls.XH
        elif name == "yi":
            return cls.YI
        elif name == "yo":
            return cls.YO
        elif name == "zh":
            return cls.ZH
        elif name == "zh-Latn":
            return cls.ZH_LATN
        elif name == "zu":
            return cls.ZU
        else:
            return cls.OTHER


class SourceTypeId(IntEnum):
    BATCH = 0
    USER = 1