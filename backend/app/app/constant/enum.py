from enum import IntEnum, Enum
from typing import List

from app.core.config import settings


class PlanId(IntEnum):
    FREE = 0
    PAID_100 = 100
    PAID_250 = 250
    PAID_300 = 300
    PAID_500 = 500
    PAID_750 = 750
    PAID_1000 = 1000
    PAID_1500 = 1500
    PAID_2000 = 2000
    PAID_2500 = 2500
    PAID_3000 = 3000
    PAID_4000 = 4000
    PAID_5000 = 5000
    PAID_6000 = 6000
    PAID_7000 = 7000
    PAID_7500 = 7500
    PAID_8000 = 8000
    PAID_9000 = 9000
    PAID_10000 = 10000
    PAID_12500 = 12500
    PAID_15000 = 15000
    PAID_17500 = 17500
    PAID_20000 = 20000
    PAID_30000 = 30000
    PAID_40000 = 40000
    PAID_50000 = 50000
    PAID_60000 = 60000
    PAID_UNLIMITED = 1000000000

    def to_max_upload(self) -> int:
        if self is self.FREE:
            return 10
        if self is self.PAID_100:
            return 100
        if self is self.PAID_250:
            return 250
        if self is self.PAID_300:
            return 300
        if self is self.PAID_500:
            return 500
        if self is self.PAID_750:
            return 750
        if self is self.PAID_1000:
            return 1000
        if self is self.PAID_1500:
            return 1500
        if self is self.PAID_2000:
            return 2000
        if self is self.PAID_2500:
            return 2500
        if self is self.PAID_3000:
            return 3000
        if self is self.PAID_4000:
            return 4000
        if self is self.PAID_5000:
            return 5000
        if self is self.PAID_6000:
            return 6000
        if self is self.PAID_7000:
            return 7000
        if self is self.PAID_7500:
            return 7500
        if self is self.PAID_8000:
            return 8000
        if self is self.PAID_9000:
            return 9000
        if self is self.PAID_10000:
            return 10000
        if self is self.PAID_12500:
            return 12500
        if self is self.PAID_15000:
            return 15000
        if self is self.PAID_17500:
            return 17500
        if self is self.PAID_20000:
            return 20000
        if self is self.PAID_30000:
            return 30000
        if self is self.PAID_40000:
            return 40000
        if self is self.PAID_50000:
            return 50000
        if self is self.PAID_60000:
            return 60000
        if self is self.PAID_UNLIMITED:
            # 上限無しを表したいが、JavascriptのInfinityがpythonには存在しないため、事実上無限の値を入力しておく
            return 1000000000
        return 10

    def to_string(self) -> str:
        if self is self.FREE:
            return "無料プラン"
        if self is self.PAID_100:
            return "特別プラン"
        if self is self.PAID_250:
            return "特別プラン"
        if self is self.PAID_300:
            return "特別プラン"
        if self is self.PAID_500:
            return "特別プラン"
        if self is self.PAID_750:
            return "特別プラン"
        if self is self.PAID_1000:
            return "スタータープラン"
        if self is self.PAID_1500:
            return "特別プラン"
        if self is self.PAID_2000:
            return "特別プラン"
        if self is self.PAID_2500:
            return "特別プラン"
        if self is self.PAID_3000:
            return "特別プラン"
        if self is self.PAID_4000:
            return "特別プラン"
        if self is self.PAID_5000:
            return "特別プラン"
        if self is self.PAID_6000:
            return "特別プラン"
        if self is self.PAID_7000:
            return "特別プラン"
        if self is self.PAID_7500:
            return "特別プラン"
        if self is self.PAID_8000:
            return "特別プラン"
        if self is self.PAID_9000:
            return "特別プラン"
        if self is self.PAID_10000:
            return "ビジネスプラン"
        if self is self.PAID_12500:
            return "特別プラン"
        if self is self.PAID_15000:
            return "特別プラン"
        if self is self.PAID_17500:
            return "特別プラン"
        if self is self.PAID_20000:
            return "特別プラン"
        if self is self.PAID_30000:
            return "特別プラン"
        if self is self.PAID_40000:
            return "特別プラン"
        if self is self.PAID_50000:
            return "特別プラン"
        if self is self.PAID_60000:
            return "特別プラン"
        if self is self.PAID_UNLIMITED:
            return "エンタープライズプラン"
        return ""


class AttachmentLimitId(IntEnum):
    LIMIT_1 = 1
    LIMIT_10 = 10
    LIMIT_50 = 50

    def to_max_upload(self) -> int:
        if self is self.LIMIT_1:
            return 1
        if self is self.LIMIT_10:
            return 10
        if self is self.LIMIT_50:
            return 50
        return 1

    def to_string(self) -> str:
        if self is self.LIMIT_1:
            return "SDS ごとに 1 つの添付ファイル"
        if self is self.LIMIT_10:
            return "SDS あたり 10 個の添付ファイル"
        if self is self.LIMIT_50:
            return "SDS あたり 50 個の添付ファイル"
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
    ERROR = 90000
    ERROR_RECONFIRMATION = 91000
    REANALYSIS_REQUEST = 100000
    REANALYSIS_PROCESSING = 110000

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
            cls.ERROR,
            cls.ERROR_RECONFIRMATION,
            cls.REANALYSIS_REQUEST,
            cls.REANALYSIS_PROCESSING,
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
        if self is self.ERROR:
            return "分析不可"
        if self is self.ERROR_RECONFIRMATION:
            return "要確認"
        if self is self.REANALYSIS_REQUEST:
            return "再分析依頼"
        if self is self.REANALYSIS_PROCESSING:
            return "再分析中"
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
        if self is self.ERROR:
            return "分析不可"
        if self is self.ERROR_RECONFIRMATION:
            return "要確認"
        if self is self.REANALYSIS_REQUEST:
            return "再分析依頼"
        if self is self.REANALYSIS_PROCESSING:
            return "再分析中"
        return ""


class CompanyFeatureId(Enum):
    MANAGE_IP_ADDRESS = "MANAGE_IP_ADDRESS"
    MANAGE_USER_PERMISSION = "MANAGE_USER_PERMISSION"
    CREATE_CHECKLIST = "CREATE_CHECKLIST"
    MANAGE_SMS_AUTHENTICATION = "MANAGE_SMS_AUTHENTICATION"
    MANAGE_SAML_AUTHENTICATION = "MANAGE_SAML_AUTHENTICATION"
    MANAGE_PERIODIC_EXPORT = "MANAGE_PERIODIC_EXPORT"
    MANAGE_SEARCH_CRITERIA = "MANAGE_SEARCH_CRITERIA"
    MANAGE_SDS_EDIT_HISTORY = "MANAGE_SDS_EDIT_HISTORY"
    ENFORCE_2FA = "ENFORCE_2FA"

    @classmethod
    def get_values(self) -> List[str]:
        return [
            self.MANAGE_IP_ADDRESS.value,
            self.MANAGE_USER_PERMISSION.value,
            self.CREATE_CHECKLIST.value,
            self.MANAGE_SMS_AUTHENTICATION.value,
            self.MANAGE_SAML_AUTHENTICATION.value,
            self.MANAGE_PERIODIC_EXPORT.value,
            self.MANAGE_SEARCH_CRITERIA.value,
            self.MANAGE_SDS_EDIT_HISTORY.value,
            self.ENFORCE_2FA.value,
        ]


class OktaGroupId(Enum):
    ASSISTANT = settings.OKTA_GROUP_ID_ASSISTANT
    SUPERVISOR = settings.OKTA_GROUP_ID_SUPERVISOR
    MANAGER = settings.OKTA_GROUP_ID_MANAGER
    ADMIN = settings.OKTA_GROUP_ID_ADMIN

    @property
    def id_list(self):
        return self.value


class RoleId(IntEnum):
    USER_VIEWER = 0
    USER_DOWNLOADABLE_VIEWER = 1
    USER_EDITOR = 90
    USER_ADMIN = 100

    def to_name(self) -> str:
        if self is self.USER_VIEWER:
            return "閲覧者"
        if self is self.USER_DOWNLOADABLE_VIEWER:
            return "ダウンロード閲覧者"
        if self is self.USER_EDITOR:
            return "編集者"
        if self is self.USER_ADMIN:
            return "管理者"
        return ""

    @classmethod
    def get_user_editer_or_more(cls) -> str:
        return [cls.USER_EDITOR, cls.USER_ADMIN]

    @classmethod
    def get_user_admin(cls) -> str:
        return [cls.USER_ADMIN]


class Permission(Enum):
    ALL_PRIVILEGES = "ALL_PRIVILEGES"
    COMPANY_EDIT = "COMPANY_EDIT"
    SDS_UPLOAD = "SDS_UPLOAD"
    SDS_READ = "SDS_READ"
    SDS_EDIT = "SDS_EDIT"
    SDS_DELETE = "SDS_DELETE"
    SDS_EXPORT = "SDS_EXPORT"
    SDS_REQUEST = "SDS_REQUEST"
    CHECK_LIST_READ = "CHECK_LIST_READ"
    CHECK_LIST_REQUEST = "CHECK_LIST_REQUEST"
    CHECK_LIST_EXPORT = "CHECK_LIST_EXPORT"
    CREATE_SIMPLE_DOWNLOAD = "CREATE_SIMPLE_DOWNLOAD"
    TAG_CREATE = "TAG_CREATE"
    TAG_EDIT = "TAG_EDIT"
    TAG_DELETE = "TAG_DELETE"
    DEPARTMENT_CREATE = "DEPARTMENT_CREATE"
    DEPARTMENT_EDIT = "DEPARTMENT_EDIT"
    DEPARTMENT_DELETE = "DEPARTMENT_DELETE"
    USER_CHANGE_ROLE = "USER_CHANGE_ROLE"
    USER_INVITE = "USER_INVITE"
    USER_DELETE = "USER_DELETE"
    ALLOWED_IP_ADDRESS_CREATE = "ALLOWED_IP_ADDRESS_CREATE"
    ALLOWED_IP_ADDRESS_DELETE = "ALLOWED_IP_ADDRESS_DELETE"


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


class Section2GHSItemId(IntEnum):
    EXPLOSIVES = 1000000
    FLAMMABLE_GASES = 1001000
    AEROSOLS = 1002000
    OXIDIZING_GASES = 1003000
    GASES_UNDER_PRESSURE = 1004000
    FLAMMABLE_LIQUIDS = 1005000
    FLAMMABLE_SOLIDS = 1006000
    SELF_REACTIVE_SUBSTANCES_AND_MIXTURES = 1007000
    PYROPHORIC_LIQUIDS = 1008000
    PYROPHORIC_SOLIDS = 1009000
    SELF_HEATING_SUBSTANCES_AND_MIXTURES = 1010000
    SUBSTANCES_AND_MIXTURES = 1011000
    OXIDIZING_LIQUIDS = 1012000
    OXIDIZING_SOLIDS = 1013000
    ORGANIC_PEROXIDES = 1014000
    CORROSIVE_TO_METALS = 1015000
    DESENSITIZED_EXPLOSIVES = 1016000
    ACUTE_TOXICITY_ORAL = 1017000
    ACUTE_TOXICITY_DERMAL = 1018000
    ACUTE_TOXICITY_INHALATION_GASES = 1019000
    ACUTE_TOXICITY_INHALATION_VAPOURS = 1020000
    ACUTE_TOXICITY_INHALATION_DUSTS = 1021000
    ACUTE_TOXICITY_INHALATION_MISTS = 1022000
    SKIN_CORROSION_IRRITATION = 1023000
    SERIOUS_EYE_DAMAGE = 1024000
    RESPIRATORY_SENSITIZATION = 1025000
    SKIN_SENSITIZATION = 1026000
    GERM_CELL_MUTAGENICITY = 1027000
    CARCINOGENICITY = 1028000
    REPRODUCTIVE_TOXICITY = 1029000
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE = 1030000
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE = 1031000
    ASPIRATION_HAZARD = 1032000
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE = 1033000
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM = 1034000
    HAZARDOUS_TO_THE_OZONE_LAYER = 1035000

    def to_text_jp(self) -> str:
        if self is self.EXPLOSIVES:
            return "火薬類・爆発物"
        if self is self.FLAMMABLE_GASES:
            return "可燃性・引火性ガス"
        if self is self.AEROSOLS:
            return "可燃性・引火性エアゾール"
        if self is self.OXIDIZING_GASES:
            return "支燃性・酸化性ガス"
        if self is self.GASES_UNDER_PRESSURE:
            return "高圧ガス"
        if self is self.FLAMMABLE_LIQUIDS:
            return "可燃性・引火性液体"
        if self is self.FLAMMABLE_SOLIDS:
            return "可燃性固体"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES:
            return "自己反応性化学品"
        if self is self.PYROPHORIC_LIQUIDS:
            return "自然発火性液体"
        if self is self.PYROPHORIC_SOLIDS:
            return "自然発火性固体"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES:
            return "自己発熱性化学品"
        if self is self.SUBSTANCES_AND_MIXTURES:
            return "水反応可燃性化学品"
        if self is self.OXIDIZING_LIQUIDS:
            return "酸化性液体"
        if self is self.OXIDIZING_SOLIDS:
            return "酸化性固体"
        if self is self.ORGANIC_PEROXIDES:
            return "有機過酸化物"
        if self is self.CORROSIVE_TO_METALS:
            return "金属腐食性物質"
        if self is self.DESENSITIZED_EXPLOSIVES:
            return "鈍性化爆発物"
        if self is self.ACUTE_TOXICITY_ORAL:
            return "急性毒性（経口）"
        if self is self.ACUTE_TOXICITY_DERMAL:
            return "急性毒性（経皮）"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES:
            return "急性毒性（吸入：気体・ガス）"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS:
            return "急性毒性（吸入：蒸気）"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS:
            return "急性毒性（吸入：粉じん）"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS:
            return "急性毒性（吸入：ミスト）"
        if self is self.SKIN_CORROSION_IRRITATION:
            return "皮膚腐食性・刺激性"
        if self is self.SERIOUS_EYE_DAMAGE:
            return "眼に対する重篤な損傷・眼刺激性"
        if self is self.RESPIRATORY_SENSITIZATION:
            return "呼吸器感作性"
        if self is self.SKIN_SENSITIZATION:
            return "皮膚感作性"
        if self is self.GERM_CELL_MUTAGENICITY:
            return "生殖細胞変異原性"
        if self is self.CARCINOGENICITY:
            return "発がん性"
        if self is self.REPRODUCTIVE_TOXICITY:
            return "生殖毒性"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE:
            return "特定標的臓器・全身毒性（単回ばく露）"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE:
            return "特定標的臓器・全身毒性（反復ばく露）"
        if self is self.ASPIRATION_HAZARD:
            return "吸引性呼吸器有害性・誤えん有害性"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE:
            return "水生環境急性有害性（短期急性）"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM:
            return "水生環境慢性有害性（長期慢性）"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER:
            return "オゾン層への有害性"
        return ""

    def to_text_en(self) -> str:
        if self is self.EXPLOSIVES:
            return "Explosives"
        if self is self.FLAMMABLE_GASES:
            return "Flammable gases （including chemically unstable gases）"
        if self is self.AEROSOLS:
            return "Aerosols"
        if self is self.OXIDIZING_GASES:
            return "Oxidizing gases"
        if self is self.GASES_UNDER_PRESSURE:
            return "Gases under pressure"
        if self is self.FLAMMABLE_LIQUIDS:
            return "Flammable liquids"
        if self is self.FLAMMABLE_SOLIDS:
            return "Flammable solids"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES:
            return "Self-reactive substances and mixtures"
        if self is self.PYROPHORIC_LIQUIDS:
            return "Pyrophoric liquids"
        if self is self.PYROPHORIC_SOLIDS:
            return "Pyrophoric solids"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES:
            return "Self-heating substances and mixtures"
        if self is self.SUBSTANCES_AND_MIXTURES:
            return "Substances and mixtures which, in contact with water, emit flamm"  # noqa E501
        if self is self.OXIDIZING_LIQUIDS:
            return "Oxidizing liquids"
        if self is self.OXIDIZING_SOLIDS:
            return "Oxidizing solids"
        if self is self.ORGANIC_PEROXIDES:
            return "Organic peroxides"
        if self is self.CORROSIVE_TO_METALS:
            return "Corrosive to metals"
        if self is self.DESENSITIZED_EXPLOSIVES:
            return "Desensitized explosives"
        if self is self.ACUTE_TOXICITY_ORAL:
            return "Acute toxicity （Oral）"
        if self is self.ACUTE_TOXICITY_DERMAL:
            return "Acute toxicity （Dermal）"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES:
            return "Acute toxicity （Inhalation: Gases）"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS:
            return "Acute toxicity （Inhalation: Vapours）"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS:
            return "Acute toxicity （Inhalation: Dusts）"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS:
            return "Acute toxicity （Inhalation: Mists）"
        if self is self.SKIN_CORROSION_IRRITATION:
            return "Skin corrosion/irritation"
        if self is self.SERIOUS_EYE_DAMAGE:
            return "Serious eye damage/eye irritation"
        if self is self.RESPIRATORY_SENSITIZATION:
            return "Respiratory sensitization"
        if self is self.SKIN_SENSITIZATION:
            return "Skin sensitization"
        if self is self.GERM_CELL_MUTAGENICITY:
            return "Germ cell mutagenicity"
        if self is self.CARCINOGENICITY:
            return "Carcinogenicity"
        if self is self.REPRODUCTIVE_TOXICITY:
            return "Reproductive toxicity"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE:
            return "Specific target organ toxicity - Single exposure"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE:
            return "Specific target organ toxicity - Repeated exposure"
        if self is self.ASPIRATION_HAZARD:
            return "Aspiration hazard"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE:
            return "Hazardous to the aquatic environment (Acute)・aquatic toxicity (Acute)"  # noqa E501
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM:
            return "Hazardous to the aquatic environment (Long-term・Chronic)・aquatic toxicity (Long-term)"  # noqa E501
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER:
            return "Hazardous to the ozone layer"
        return ""


class Section2GHSCategoryId(IntEnum):
    DEFAULT = 0
    NOT_CATEGORIZABLE = 9999999
    EXPLOSIVES_UNSTABLE_EXPLOSIVE = 2000000
    EXPLOSIVES_DIVISION1_1 = 2000001
    EXPLOSIVES_DIVISION1_2 = 2000002
    EXPLOSIVES_DIVISION1_3 = 2000003
    EXPLOSIVES_DIVISION1_4 = 2000004
    EXPLOSIVES_DIVISION1_5 = 2000005
    EXPLOSIVES_DIVISION1_6 = 2000006
    FLAMMABLE_GASES_CATEGORY_1 = 2001000
    FLAMMABLE_GASES_CATEGORY_1A = 2001001
    FLAMMABLE_GASES_CATEGORY_1B = 2001002
    FLAMMABLE_GASES_CATEGORY_1C = 2001003
    FLAMMABLE_GASES_CATEGORY_2 = 2001004
    FLAMMABLE_GASES_CATEGORY_2A = 2001005
    FLAMMABLE_GASES_CATEGORY_2B = 2001006
    FLAMMABLE_GASES_CATEGORY_2C = 2001007
    FLAMMABLE_GASES_CATEGORY_3 = 2001008
    FLAMMABLE_GASES_CATEGORY_3A = 2001009
    FLAMMABLE_GASES_CATEGORY_3B = 2001010
    FLAMMABLE_GASES_CATEGORY_3C = 2001011
    FLAMMABLE_GASES_CATEGORY_4 = 2001012
    FLAMMABLE_GASES_CATEGORY_4A = 2001013
    FLAMMABLE_GASES_CATEGORY_4B = 2001014
    FLAMMABLE_GASES_CATEGORY_4C = 2001015
    FLAMMABLE_GASES_CATEGORY_5 = 2001016
    FLAMMABLE_GASES_CATEGORY_5A = 2001017
    FLAMMABLE_GASES_CATEGORY_5B = 2001018
    FLAMMABLE_GASES_CATEGORY_5C = 2001019
    AEROSOLS_CATEGORY_1 = 2002000
    AEROSOLS_CATEGORY_1A = 2002001
    AEROSOLS_CATEGORY_1B = 2002002
    AEROSOLS_CATEGORY_1C = 2002003
    AEROSOLS_CATEGORY_2 = 2002004
    AEROSOLS_CATEGORY_2A = 2002005
    AEROSOLS_CATEGORY_2B = 2002006
    AEROSOLS_CATEGORY_2C = 2002007
    AEROSOLS_CATEGORY_3 = 2002008
    AEROSOLS_CATEGORY_3A = 2002009
    AEROSOLS_CATEGORY_3B = 2002010
    AEROSOLS_CATEGORY_3C = 2002011
    AEROSOLS_CATEGORY_4 = 2002012
    AEROSOLS_CATEGORY_4A = 2002013
    AEROSOLS_CATEGORY_4B = 2002014
    AEROSOLS_CATEGORY_4C = 2002015
    AEROSOLS_CATEGORY_5 = 2002016
    AEROSOLS_CATEGORY_5A = 2002017
    AEROSOLS_CATEGORY_5B = 2002018
    AEROSOLS_CATEGORY_5C = 2002019
    OXIDIZING_GASES_CATEGORY_1 = 2003000
    OXIDIZING_GASES_CATEGORY_1A = 2003001
    OXIDIZING_GASES_CATEGORY_1B = 2003002
    OXIDIZING_GASES_CATEGORY_1C = 2003003
    OXIDIZING_GASES_CATEGORY_2 = 2003004
    OXIDIZING_GASES_CATEGORY_2A = 2003005
    OXIDIZING_GASES_CATEGORY_2B = 2003006
    OXIDIZING_GASES_CATEGORY_2C = 2003007
    OXIDIZING_GASES_CATEGORY_3 = 2003008
    OXIDIZING_GASES_CATEGORY_3A = 2003009
    OXIDIZING_GASES_CATEGORY_3B = 2003010
    OXIDIZING_GASES_CATEGORY_3C = 2003011
    OXIDIZING_GASES_CATEGORY_4 = 2003012
    OXIDIZING_GASES_CATEGORY_4A = 2003013
    OXIDIZING_GASES_CATEGORY_4B = 2003014
    OXIDIZING_GASES_CATEGORY_4C = 2003015
    OXIDIZING_GASES_CATEGORY_5 = 2003016
    OXIDIZING_GASES_CATEGORY_5A = 2003017
    OXIDIZING_GASES_CATEGORY_5B = 2003018
    OXIDIZING_GASES_CATEGORY_5C = 2003019
    GASES_UNDER_PRESSURE_COMPRESSEDGAS = 2004000
    GASES_UNDER_PRESSURE_LIQUEFIEDGAS = 2004001
    GASES_UNDER_PRESSURE_REFRIGERATEDLIQUEFIEDGAS = 2004002
    GASES_UNDER_PRESSURE_DISSOLVEDGAS = 2004003
    FLAMMABLE_LIQUIDS_CATEGORY_1 = 2005000
    FLAMMABLE_LIQUIDS_CATEGORY_1A = 2005001
    FLAMMABLE_LIQUIDS_CATEGORY_1B = 2005002
    FLAMMABLE_LIQUIDS_CATEGORY_1C = 2005003
    FLAMMABLE_LIQUIDS_CATEGORY_2 = 2005004
    FLAMMABLE_LIQUIDS_CATEGORY_2A = 2005005
    FLAMMABLE_LIQUIDS_CATEGORY_2B = 2005006
    FLAMMABLE_LIQUIDS_CATEGORY_2C = 2005007
    FLAMMABLE_LIQUIDS_CATEGORY_3 = 2005008
    FLAMMABLE_LIQUIDS_CATEGORY_3A = 2005009
    FLAMMABLE_LIQUIDS_CATEGORY_3B = 2005010
    FLAMMABLE_LIQUIDS_CATEGORY_3C = 2005011
    FLAMMABLE_LIQUIDS_CATEGORY_4 = 2005012
    FLAMMABLE_LIQUIDS_CATEGORY_4A = 2005013
    FLAMMABLE_LIQUIDS_CATEGORY_4B = 2005014
    FLAMMABLE_LIQUIDS_CATEGORY_4C = 2005015
    FLAMMABLE_LIQUIDS_CATEGORY_5 = 2005016
    FLAMMABLE_LIQUIDS_CATEGORY_5A = 2005017
    FLAMMABLE_LIQUIDS_CATEGORY_5B = 2005018
    FLAMMABLE_LIQUIDS_CATEGORY_5C = 2005019
    FLAMMABLE_SOLIDS_CATEGORY_1 = 2006000
    FLAMMABLE_SOLIDS_CATEGORY_1A = 2006001
    FLAMMABLE_SOLIDS_CATEGORY_1B = 2006002
    FLAMMABLE_SOLIDS_CATEGORY_1C = 2006003
    FLAMMABLE_SOLIDS_CATEGORY_2 = 2006004
    FLAMMABLE_SOLIDS_CATEGORY_2A = 2006005
    FLAMMABLE_SOLIDS_CATEGORY_2B = 2006006
    FLAMMABLE_SOLIDS_CATEGORY_2C = 2006007
    FLAMMABLE_SOLIDS_CATEGORY_3 = 2006008
    FLAMMABLE_SOLIDS_CATEGORY_3A = 2006009
    FLAMMABLE_SOLIDS_CATEGORY_3B = 2006010
    FLAMMABLE_SOLIDS_CATEGORY_3C = 2006011
    FLAMMABLE_SOLIDS_CATEGORY_4 = 2006012
    FLAMMABLE_SOLIDS_CATEGORY_4A = 2006013
    FLAMMABLE_SOLIDS_CATEGORY_4B = 2006014
    FLAMMABLE_SOLIDS_CATEGORY_4C = 2006015
    FLAMMABLE_SOLIDS_CATEGORY_5 = 2006016
    FLAMMABLE_SOLIDS_CATEGORY_5A = 2006017
    FLAMMABLE_SOLIDS_CATEGORY_5B = 2006018
    FLAMMABLE_SOLIDS_CATEGORY_5C = 2006019
    SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_A = 2007000
    SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_B = 2007001
    SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_C = 2007002
    SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_D = 2007003
    SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_E = 2007004
    SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_F = 2007005
    SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_G = 2007006
    PYROPHORIC_LIQUIDS_CATEGORY_1 = 2008000
    PYROPHORIC_LIQUIDS_CATEGORY_1A = 2008001
    PYROPHORIC_LIQUIDS_CATEGORY_1B = 2008002
    PYROPHORIC_LIQUIDS_CATEGORY_1C = 2008003
    PYROPHORIC_LIQUIDS_CATEGORY_2 = 2008004
    PYROPHORIC_LIQUIDS_CATEGORY_2A = 2008005
    PYROPHORIC_LIQUIDS_CATEGORY_2B = 2008006
    PYROPHORIC_LIQUIDS_CATEGORY_2C = 2008007
    PYROPHORIC_LIQUIDS_CATEGORY_3 = 2008008
    PYROPHORIC_LIQUIDS_CATEGORY_3A = 2008009
    PYROPHORIC_LIQUIDS_CATEGORY_3B = 2008010
    PYROPHORIC_LIQUIDS_CATEGORY_3C = 2008011
    PYROPHORIC_LIQUIDS_CATEGORY_4 = 2008012
    PYROPHORIC_LIQUIDS_CATEGORY_4A = 2008013
    PYROPHORIC_LIQUIDS_CATEGORY_4B = 2008014
    PYROPHORIC_LIQUIDS_CATEGORY_4C = 2008015
    PYROPHORIC_LIQUIDS_CATEGORY_5 = 2008016
    PYROPHORIC_LIQUIDS_CATEGORY_5A = 2008017
    PYROPHORIC_LIQUIDS_CATEGORY_5B = 2008018
    PYROPHORIC_LIQUIDS_CATEGORY_5C = 2008019
    PYROPHORIC_SOLIDS_CATEGORY_1 = 2009000
    PYROPHORIC_SOLIDS_CATEGORY_1A = 2009001
    PYROPHORIC_SOLIDS_CATEGORY_1B = 2009002
    PYROPHORIC_SOLIDS_CATEGORY_1C = 2009003
    PYROPHORIC_SOLIDS_CATEGORY_2 = 2009004
    PYROPHORIC_SOLIDS_CATEGORY_2A = 2009005
    PYROPHORIC_SOLIDS_CATEGORY_2B = 2009006
    PYROPHORIC_SOLIDS_CATEGORY_2C = 2009007
    PYROPHORIC_SOLIDS_CATEGORY_3 = 2009008
    PYROPHORIC_SOLIDS_CATEGORY_3A = 2009009
    PYROPHORIC_SOLIDS_CATEGORY_3B = 2009010
    PYROPHORIC_SOLIDS_CATEGORY_3C = 2009011
    PYROPHORIC_SOLIDS_CATEGORY_4 = 2009012
    PYROPHORIC_SOLIDS_CATEGORY_4A = 2009013
    PYROPHORIC_SOLIDS_CATEGORY_4B = 2009014
    PYROPHORIC_SOLIDS_CATEGORY_4C = 2009015
    PYROPHORIC_SOLIDS_CATEGORY_5 = 2009016
    PYROPHORIC_SOLIDS_CATEGORY_5A = 2009017
    PYROPHORIC_SOLIDS_CATEGORY_5B = 2009018
    PYROPHORIC_SOLIDS_CATEGORY_5C = 2009019
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1 = 2010000
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1A = 2010001
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1B = 2010002
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1C = 2010003
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2 = 2010004
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2A = 2010005
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2B = 2010006
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2C = 2010007
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3 = 2010008
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3A = 2010009
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3B = 2010010
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3C = 2010011
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_4 = 2010012
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_4A = 2010013
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_4B = 2010014
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_4C = 2010015
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_5 = 2010016
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_5A = 2010017
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_5B = 2010018
    SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_5C = 2010019
    SUBSTANCES_AND_MIXTURES_CATEGORY_1 = 2011000
    SUBSTANCES_AND_MIXTURES_CATEGORY_1A = 2011001
    SUBSTANCES_AND_MIXTURES_CATEGORY_1B = 2011002
    SUBSTANCES_AND_MIXTURES_CATEGORY_1C = 2011003
    SUBSTANCES_AND_MIXTURES_CATEGORY_2 = 2011004
    SUBSTANCES_AND_MIXTURES_CATEGORY_2A = 2011005
    SUBSTANCES_AND_MIXTURES_CATEGORY_2B = 2011006
    SUBSTANCES_AND_MIXTURES_CATEGORY_2C = 2011007
    SUBSTANCES_AND_MIXTURES_CATEGORY_3 = 2011008
    SUBSTANCES_AND_MIXTURES_CATEGORY_3A = 2011009
    SUBSTANCES_AND_MIXTURES_CATEGORY_3B = 2011010
    SUBSTANCES_AND_MIXTURES_CATEGORY_3C = 2011011
    SUBSTANCES_AND_MIXTURES_CATEGORY_4 = 2011012
    SUBSTANCES_AND_MIXTURES_CATEGORY_4A = 2011013
    SUBSTANCES_AND_MIXTURES_CATEGORY_4B = 2011014
    SUBSTANCES_AND_MIXTURES_CATEGORY_4C = 2011015
    SUBSTANCES_AND_MIXTURES_CATEGORY_5 = 2011016
    SUBSTANCES_AND_MIXTURES_CATEGORY_5A = 2011017
    SUBSTANCES_AND_MIXTURES_CATEGORY_5B = 2011018
    SUBSTANCES_AND_MIXTURES_CATEGORY_5C = 2011019
    OXIDIZING_LIQUIDS_CATEGORY_1 = 2012000
    OXIDIZING_LIQUIDS_CATEGORY_1A = 2012001
    OXIDIZING_LIQUIDS_CATEGORY_1B = 2012002
    OXIDIZING_LIQUIDS_CATEGORY_1C = 2012003
    OXIDIZING_LIQUIDS_CATEGORY_2 = 2012004
    OXIDIZING_LIQUIDS_CATEGORY_2A = 2012005
    OXIDIZING_LIQUIDS_CATEGORY_2B = 2012006
    OXIDIZING_LIQUIDS_CATEGORY_2C = 2012007
    OXIDIZING_LIQUIDS_CATEGORY_3 = 2012008
    OXIDIZING_LIQUIDS_CATEGORY_3A = 2012009
    OXIDIZING_LIQUIDS_CATEGORY_3B = 2012010
    OXIDIZING_LIQUIDS_CATEGORY_3C = 2012011
    OXIDIZING_LIQUIDS_CATEGORY_4 = 2012012
    OXIDIZING_LIQUIDS_CATEGORY_4A = 2012013
    OXIDIZING_LIQUIDS_CATEGORY_4B = 2012014
    OXIDIZING_LIQUIDS_CATEGORY_4C = 2012015
    OXIDIZING_LIQUIDS_CATEGORY_5 = 2012016
    OXIDIZING_LIQUIDS_CATEGORY_5A = 2012017
    OXIDIZING_LIQUIDS_CATEGORY_5B = 2012018
    OXIDIZING_LIQUIDS_CATEGORY_5C = 2012019
    OXIDIZING_SOLIDS_CATEGORY_1 = 2013000
    OXIDIZING_SOLIDS_CATEGORY_1A = 2013001
    OXIDIZING_SOLIDS_CATEGORY_1B = 2013002
    OXIDIZING_SOLIDS_CATEGORY_1C = 2013003
    OXIDIZING_SOLIDS_CATEGORY_2 = 2013004
    OXIDIZING_SOLIDS_CATEGORY_2A = 2013005
    OXIDIZING_SOLIDS_CATEGORY_2B = 2013006
    OXIDIZING_SOLIDS_CATEGORY_2C = 2013007
    OXIDIZING_SOLIDS_CATEGORY_3 = 2013008
    OXIDIZING_SOLIDS_CATEGORY_3A = 2013009
    OXIDIZING_SOLIDS_CATEGORY_3B = 2013010
    OXIDIZING_SOLIDS_CATEGORY_3C = 2013011
    OXIDIZING_SOLIDS_CATEGORY_4 = 2013012
    OXIDIZING_SOLIDS_CATEGORY_4A = 2013013
    OXIDIZING_SOLIDS_CATEGORY_4B = 2013014
    OXIDIZING_SOLIDS_CATEGORY_4C = 2013015
    OXIDIZING_SOLIDS_CATEGORY_5 = 2013016
    OXIDIZING_SOLIDS_CATEGORY_5A = 2013017
    OXIDIZING_SOLIDS_CATEGORY_5B = 2013018
    OXIDIZING_SOLIDS_CATEGORY_5C = 2013019
    ORGANIC_PEROXIDES_TYPEA = 2014000
    ORGANIC_PEROXIDES_TYPEB = 2014001
    ORGANIC_PEROXIDES_TYPEC = 2014002
    ORGANIC_PEROXIDES_TYPED = 2014003
    ORGANIC_PEROXIDES_TYPEE = 2014004
    ORGANIC_PEROXIDES_TYPEF = 2014005
    ORGANIC_PEROXIDES_TYPEG = 2014006
    CORROSIVE_TO_METALS_CATEGORY_1 = 2015000
    CORROSIVE_TO_METALS_CATEGORY_1A = 2015001
    CORROSIVE_TO_METALS_CATEGORY_1B = 2015002
    CORROSIVE_TO_METALS_CATEGORY_1C = 2015003
    CORROSIVE_TO_METALS_CATEGORY_2 = 2015004
    CORROSIVE_TO_METALS_CATEGORY_2A = 2015005
    CORROSIVE_TO_METALS_CATEGORY_2B = 2015006
    CORROSIVE_TO_METALS_CATEGORY_2C = 2015007
    CORROSIVE_TO_METALS_CATEGORY_3 = 2015008
    CORROSIVE_TO_METALS_CATEGORY_3A = 2015009
    CORROSIVE_TO_METALS_CATEGORY_3B = 2015010
    CORROSIVE_TO_METALS_CATEGORY_3C = 2015011
    CORROSIVE_TO_METALS_CATEGORY_4 = 2015012
    CORROSIVE_TO_METALS_CATEGORY_4A = 2015013
    CORROSIVE_TO_METALS_CATEGORY_4B = 2015014
    CORROSIVE_TO_METALS_CATEGORY_4C = 2015015
    CORROSIVE_TO_METALS_CATEGORY_5 = 2015016
    CORROSIVE_TO_METALS_CATEGORY_5A = 2015017
    CORROSIVE_TO_METALS_CATEGORY_5B = 2015018
    CORROSIVE_TO_METALS_CATEGORY_5C = 2015019
    DESENSITIZED_EXPLOSIVES_CATEGORY_1 = 2016000
    DESENSITIZED_EXPLOSIVES_CATEGORY_1A = 2016001
    DESENSITIZED_EXPLOSIVES_CATEGORY_1B = 2016002
    DESENSITIZED_EXPLOSIVES_CATEGORY_1C = 2016003
    DESENSITIZED_EXPLOSIVES_CATEGORY_2 = 2016004
    DESENSITIZED_EXPLOSIVES_CATEGORY_2A = 2016005
    DESENSITIZED_EXPLOSIVES_CATEGORY_2B = 2016006
    DESENSITIZED_EXPLOSIVES_CATEGORY_2C = 2016007
    DESENSITIZED_EXPLOSIVES_CATEGORY_3 = 2016008
    DESENSITIZED_EXPLOSIVES_CATEGORY_3A = 2016009
    DESENSITIZED_EXPLOSIVES_CATEGORY_3B = 2016010
    DESENSITIZED_EXPLOSIVES_CATEGORY_3C = 2016011
    DESENSITIZED_EXPLOSIVES_CATEGORY_4 = 2016012
    DESENSITIZED_EXPLOSIVES_CATEGORY_4A = 2016013
    DESENSITIZED_EXPLOSIVES_CATEGORY_4B = 2016014
    DESENSITIZED_EXPLOSIVES_CATEGORY_4C = 2016015
    DESENSITIZED_EXPLOSIVES_CATEGORY_5 = 2016016
    DESENSITIZED_EXPLOSIVES_CATEGORY_5A = 2016017
    DESENSITIZED_EXPLOSIVES_CATEGORY_5B = 2016018
    DESENSITIZED_EXPLOSIVES_CATEGORY_5C = 2016019
    ACUTE_TOXICITY_ORAL_CATEGORY_1 = 2017000
    ACUTE_TOXICITY_ORAL_CATEGORY_1A = 2017001
    ACUTE_TOXICITY_ORAL_CATEGORY_1B = 2017002
    ACUTE_TOXICITY_ORAL_CATEGORY_1C = 2017003
    ACUTE_TOXICITY_ORAL_CATEGORY_2 = 2017004
    ACUTE_TOXICITY_ORAL_CATEGORY_2A = 2017005
    ACUTE_TOXICITY_ORAL_CATEGORY_2B = 2017006
    ACUTE_TOXICITY_ORAL_CATEGORY_2C = 2017007
    ACUTE_TOXICITY_ORAL_CATEGORY_3 = 2017008
    ACUTE_TOXICITY_ORAL_CATEGORY_3A = 2017009
    ACUTE_TOXICITY_ORAL_CATEGORY_3B = 2017010
    ACUTE_TOXICITY_ORAL_CATEGORY_3C = 2017011
    ACUTE_TOXICITY_ORAL_CATEGORY_4 = 2017012
    ACUTE_TOXICITY_ORAL_CATEGORY_4A = 2017013
    ACUTE_TOXICITY_ORAL_CATEGORY_4B = 2017014
    ACUTE_TOXICITY_ORAL_CATEGORY_4C = 2017015
    ACUTE_TOXICITY_ORAL_CATEGORY_5 = 2017016
    ACUTE_TOXICITY_ORAL_CATEGORY_5A = 2017017
    ACUTE_TOXICITY_ORAL_CATEGORY_5B = 2017018
    ACUTE_TOXICITY_ORAL_CATEGORY_5C = 2017019
    ACUTE_TOXICITY_DERMAL_CATEGORY_1 = 2018000
    ACUTE_TOXICITY_DERMAL_CATEGORY_1A = 2018001
    ACUTE_TOXICITY_DERMAL_CATEGORY_1B = 2018002
    ACUTE_TOXICITY_DERMAL_CATEGORY_1C = 2018003
    ACUTE_TOXICITY_DERMAL_CATEGORY_2 = 2018004
    ACUTE_TOXICITY_DERMAL_CATEGORY_2A = 2018005
    ACUTE_TOXICITY_DERMAL_CATEGORY_2B = 2018006
    ACUTE_TOXICITY_DERMAL_CATEGORY_2C = 2018007
    ACUTE_TOXICITY_DERMAL_CATEGORY_3 = 2018008
    ACUTE_TOXICITY_DERMAL_CATEGORY_3A = 2018009
    ACUTE_TOXICITY_DERMAL_CATEGORY_3B = 2018010
    ACUTE_TOXICITY_DERMAL_CATEGORY_3C = 2018011
    ACUTE_TOXICITY_DERMAL_CATEGORY_4 = 2018012
    ACUTE_TOXICITY_DERMAL_CATEGORY_4A = 2018013
    ACUTE_TOXICITY_DERMAL_CATEGORY_4B = 2018014
    ACUTE_TOXICITY_DERMAL_CATEGORY_4C = 2018015
    ACUTE_TOXICITY_DERMAL_CATEGORY_5 = 2018016
    ACUTE_TOXICITY_DERMAL_CATEGORY_5A = 2018017
    ACUTE_TOXICITY_DERMAL_CATEGORY_5B = 2018018
    ACUTE_TOXICITY_DERMAL_CATEGORY_5C = 2018019
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1 = 2019000
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1A = 2019001
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1B = 2019002
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1C = 2019003
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2 = 2019004
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2A = 2019005
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2B = 2019006
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2C = 2019007
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3 = 2019008
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3A = 2019009
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3B = 2019010
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3C = 2019011
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_4 = 2019012
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_4A = 2019013
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_4B = 2019014
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_4C = 2019015
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_5 = 2019016
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_5A = 2019017
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_5B = 2019018
    ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_5C = 2019019
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1 = 2020000
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1A = 2020001
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1B = 2020002
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1C = 2020003
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2 = 2020004
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2A = 2020005
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2B = 2020006
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2C = 2020007
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3 = 2020008
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3A = 2020009
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3B = 2020010
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3C = 2020011
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_4 = 2020012
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_4A = 2020013
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_4B = 2020014
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_4C = 2020015
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_5 = 2020016
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_5A = 2020017
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_5B = 2020018
    ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_5C = 2020019
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1 = 2021000
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1A = 2021001
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1B = 2021002
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1C = 2021003
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2 = 2021004
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2A = 2021005
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2B = 2021006
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2C = 2021007
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3 = 2021008
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3A = 2021009
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3B = 2021010
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3C = 2021011
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_4A = 2021012
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_4B = 2021013
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_4C = 2021014
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_4 = 2021015
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_5 = 2021016
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_5A = 2021017
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_5B = 2021018
    ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_5C = 2021019
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1 = 2022000
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1A = 2022001
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1B = 2022002
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1C = 2022003
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2 = 2022004
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2A = 2022005
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2B = 2022006
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2C = 2022007
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3 = 2022008
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3A = 2022009
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3B = 2022010
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3C = 2022011
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_4 = 2022012
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_4A = 2022013
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_4B = 2022014
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_4C = 2022015
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_5 = 2022016
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_5A = 2022017
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_5B = 2022018
    ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_5C = 2022019
    SKIN_CORROSION_IRRITATION_CATEGORY_1 = 2023000
    SKIN_CORROSION_IRRITATION_CATEGORY_1A = 2023001
    SKIN_CORROSION_IRRITATION_CATEGORY_1B = 2023002
    SKIN_CORROSION_IRRITATION_CATEGORY_1C = 2023003
    SKIN_CORROSION_IRRITATION_CATEGORY_2 = 2023004
    SKIN_CORROSION_IRRITATION_CATEGORY_2A = 2023005
    SKIN_CORROSION_IRRITATION_CATEGORY_2B = 2023006
    SKIN_CORROSION_IRRITATION_CATEGORY_2C = 2023007
    SKIN_CORROSION_IRRITATION_CATEGORY_3 = 2023008
    SKIN_CORROSION_IRRITATION_CATEGORY_3A = 2023009
    SKIN_CORROSION_IRRITATION_CATEGORY_3B = 2023010
    SKIN_CORROSION_IRRITATION_CATEGORY_3C = 2023011
    SKIN_CORROSION_IRRITATION_CATEGORY_4 = 2023012
    SKIN_CORROSION_IRRITATION_CATEGORY_4A = 2023013
    SKIN_CORROSION_IRRITATION_CATEGORY_4B = 2023014
    SKIN_CORROSION_IRRITATION_CATEGORY_4C = 2023015
    SKIN_CORROSION_IRRITATION_CATEGORY_5 = 2023016
    SKIN_CORROSION_IRRITATION_CATEGORY_5A = 2023017
    SKIN_CORROSION_IRRITATION_CATEGORY_5B = 2023018
    SKIN_CORROSION_IRRITATION_CATEGORY_5C = 2023019
    SERIOUS_EYE_DAMAGE_CATEGORY_1 = 2024000
    SERIOUS_EYE_DAMAGE_CATEGORY_1A = 2024001
    SERIOUS_EYE_DAMAGE_CATEGORY_1B = 2024002
    SERIOUS_EYE_DAMAGE_CATEGORY_1C = 2024003
    SERIOUS_EYE_DAMAGE_CATEGORY_2 = 2024004
    SERIOUS_EYE_DAMAGE_CATEGORY_2A = 2024005
    SERIOUS_EYE_DAMAGE_CATEGORY_2B = 2024006
    SERIOUS_EYE_DAMAGE_CATEGORY_2C = 2024007
    SERIOUS_EYE_DAMAGE_CATEGORY_3 = 2024008
    SERIOUS_EYE_DAMAGE_CATEGORY_3A = 2024009
    SERIOUS_EYE_DAMAGE_CATEGORY_3B = 2024010
    SERIOUS_EYE_DAMAGE_CATEGORY_3C = 2024011
    SERIOUS_EYE_DAMAGE_CATEGORY_4 = 2024012
    SERIOUS_EYE_DAMAGE_CATEGORY_4A = 2024013
    SERIOUS_EYE_DAMAGE_CATEGORY_4B = 2024014
    SERIOUS_EYE_DAMAGE_CATEGORY_4C = 2024015
    SERIOUS_EYE_DAMAGE_CATEGORY_5 = 2024016
    SERIOUS_EYE_DAMAGE_CATEGORY_5A = 2024017
    SERIOUS_EYE_DAMAGE_CATEGORY_5B = 2024018
    SERIOUS_EYE_DAMAGE_CATEGORY_5C = 2024019
    RESPIRATORY_SENSITIZATION_CATEGORY_1 = 2025000
    RESPIRATORY_SENSITIZATION_CATEGORY_1A = 2025001
    RESPIRATORY_SENSITIZATION_CATEGORY_1B = 2025002
    RESPIRATORY_SENSITIZATION_CATEGORY_1C = 2025003
    RESPIRATORY_SENSITIZATION_CATEGORY_2 = 2025004
    RESPIRATORY_SENSITIZATION_CATEGORY_2A = 2025005
    RESPIRATORY_SENSITIZATION_CATEGORY_2B = 2025006
    RESPIRATORY_SENSITIZATION_CATEGORY_2C = 2025007
    RESPIRATORY_SENSITIZATION_CATEGORY_3 = 2025008
    RESPIRATORY_SENSITIZATION_CATEGORY_3A = 2025009
    RESPIRATORY_SENSITIZATION_CATEGORY_3B = 2025010
    RESPIRATORY_SENSITIZATION_CATEGORY_3C = 2025011
    RESPIRATORY_SENSITIZATION_CATEGORY_4 = 2025012
    RESPIRATORY_SENSITIZATION_CATEGORY_4A = 2025013
    RESPIRATORY_SENSITIZATION_CATEGORY_4B = 2025014
    RESPIRATORY_SENSITIZATION_CATEGORY_4C = 2025015
    RESPIRATORY_SENSITIZATION_CATEGORY_5 = 2025016
    RESPIRATORY_SENSITIZATION_CATEGORY_5A = 2025017
    RESPIRATORY_SENSITIZATION_CATEGORY_5B = 2025018
    RESPIRATORY_SENSITIZATION_CATEGORY_5C = 2025019
    SKIN_SENSITIZATION_CATEGORY_1 = 2026000
    SKIN_SENSITIZATION_CATEGORY_1A = 2026001
    SKIN_SENSITIZATION_CATEGORY_1B = 2026002
    SKIN_SENSITIZATION_CATEGORY_1C = 2026003
    SKIN_SENSITIZATION_CATEGORY_2 = 2026004
    SKIN_SENSITIZATION_CATEGORY_2A = 2026005
    SKIN_SENSITIZATION_CATEGORY_2B = 2026006
    SKIN_SENSITIZATION_CATEGORY_2C = 2026007
    SKIN_SENSITIZATION_CATEGORY_3 = 2026008
    SKIN_SENSITIZATION_CATEGORY_3A = 2026009
    SKIN_SENSITIZATION_CATEGORY_3B = 2026010
    SKIN_SENSITIZATION_CATEGORY_3C = 2026011
    SKIN_SENSITIZATION_CATEGORY_4 = 2026012
    SKIN_SENSITIZATION_CATEGORY_4A = 2026013
    SKIN_SENSITIZATION_CATEGORY_4B = 2026014
    SKIN_SENSITIZATION_CATEGORY_4C = 2026015
    SKIN_SENSITIZATION_CATEGORY_5 = 2026016
    SKIN_SENSITIZATION_CATEGORY_5A = 2026017
    SKIN_SENSITIZATION_CATEGORY_5B = 2026018
    SKIN_SENSITIZATION_CATEGORY_5C = 2026019
    GERM_CELL_MUTAGENICITY_CATEGORY_1 = 2027000
    GERM_CELL_MUTAGENICITY_CATEGORY_1A = 2027001
    GERM_CELL_MUTAGENICITY_CATEGORY_1B = 2027002
    GERM_CELL_MUTAGENICITY_CATEGORY_1C = 2027003
    GERM_CELL_MUTAGENICITY_CATEGORY_2 = 2027004
    GERM_CELL_MUTAGENICITY_CATEGORY_2A = 2027005
    GERM_CELL_MUTAGENICITY_CATEGORY_2B = 2027006
    GERM_CELL_MUTAGENICITY_CATEGORY_2C = 2027007
    GERM_CELL_MUTAGENICITY_CATEGORY_3 = 2027008
    GERM_CELL_MUTAGENICITY_CATEGORY_3A = 2027009
    GERM_CELL_MUTAGENICITY_CATEGORY_3B = 2027010
    GERM_CELL_MUTAGENICITY_CATEGORY_3C = 2027011
    GERM_CELL_MUTAGENICITY_CATEGORY_4 = 2027012
    GERM_CELL_MUTAGENICITY_CATEGORY_4A = 2027013
    GERM_CELL_MUTAGENICITY_CATEGORY_4B = 2027014
    GERM_CELL_MUTAGENICITY_CATEGORY_4C = 2027015
    GERM_CELL_MUTAGENICITY_CATEGORY_5 = 2027016
    GERM_CELL_MUTAGENICITY_CATEGORY_5A = 2027017
    GERM_CELL_MUTAGENICITY_CATEGORY_5B = 2027018
    GERM_CELL_MUTAGENICITY_CATEGORY_5C = 2027019
    CARCINOGENICITY_CATEGORY_1 = 2028000
    CARCINOGENICITY_CATEGORY_1A = 2028001
    CARCINOGENICITY_CATEGORY_1B = 2028002
    CARCINOGENICITY_CATEGORY_1C = 2028003
    CARCINOGENICITY_CATEGORY_2 = 2028004
    CARCINOGENICITY_CATEGORY_2A = 2028005
    CARCINOGENICITY_CATEGORY_2B = 2028006
    CARCINOGENICITY_CATEGORY_2C = 2028007
    CARCINOGENICITY_CATEGORY_3 = 2028008
    CARCINOGENICITY_CATEGORY_3A = 2028009
    CARCINOGENICITY_CATEGORY_3B = 2028010
    CARCINOGENICITY_CATEGORY_3C = 2028011
    CARCINOGENICITY_CATEGORY_4 = 2028012
    CARCINOGENICITY_CATEGORY_4A = 2028013
    CARCINOGENICITY_CATEGORY_4B = 2028014
    CARCINOGENICITY_CATEGORY_4C = 2028015
    CARCINOGENICITY_CATEGORY_5 = 2028016
    CARCINOGENICITY_CATEGORY_5A = 2028017
    CARCINOGENICITY_CATEGORY_5B = 2028018
    CARCINOGENICITY_CATEGORY_5C = 2028019
    REPRODUCTIVE_TOXICITY_CATEGORY_1 = 2029000
    REPRODUCTIVE_TOXICITY_CATEGORY_1A = 2029001
    REPRODUCTIVE_TOXICITY_CATEGORY_1B = 2029002
    REPRODUCTIVE_TOXICITY_CATEGORY_1C = 2029003
    REPRODUCTIVE_TOXICITY_CATEGORY_2 = 2029004
    REPRODUCTIVE_TOXICITY_CATEGORY_2A = 2029005
    REPRODUCTIVE_TOXICITY_CATEGORY_2B = 2029006
    REPRODUCTIVE_TOXICITY_CATEGORY_2C = 2029007
    REPRODUCTIVE_TOXICITY_CATEGORY_3 = 2029008
    REPRODUCTIVE_TOXICITY_CATEGORY_3A = 2029009
    REPRODUCTIVE_TOXICITY_CATEGORY_3B = 2029010
    REPRODUCTIVE_TOXICITY_CATEGORY_3C = 2029011
    REPRODUCTIVE_TOXICITY_CATEGORY_4 = 2029012
    REPRODUCTIVE_TOXICITY_CATEGORY_4A = 2029013
    REPRODUCTIVE_TOXICITY_CATEGORY_4B = 2029014
    REPRODUCTIVE_TOXICITY_CATEGORY_4C = 2029015
    REPRODUCTIVE_TOXICITY_CATEGORY_5 = 2029016
    REPRODUCTIVE_TOXICITY_CATEGORY_5A = 2029017
    REPRODUCTIVE_TOXICITY_CATEGORY_5B = 2029018
    REPRODUCTIVE_TOXICITY_CATEGORY_5C = 2029019
    REPRODUCTIVE_TOXICITY_CATEGORY_ADDITIONAL = 2029020
    REPRODUCTIVE_TOXICITY_NOT_CATEGORY_ADDITIONAL = 2029021
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1 = 2030000
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1A = 2030001
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1B = 2030002
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1C = 2030003
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2 = 2030004
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2A = 2030005
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2B = 2030006
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2C = 2030007
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3 = 2030008
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3A = 2030009
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3B = 2030010
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3C = 2030011
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_4 = 2030012
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_4A = 2030013
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_4B = 2030014
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_4C = 2030015
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_5 = 2030016
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_5A = 2030017
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_5B = 2030018
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_5C = 2030019
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1 = 2031000
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1A = 2031001
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1B = 2031002
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1C = 2031003
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2 = 2031004
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2A = 2031005
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2B = 2031006
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2C = 2031007
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3 = 2031008
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3A = 2031009
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3B = 2031010
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3C = 2031011
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_4 = 2031012
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_4A = 2031013
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_4B = 2031014
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_4C = 2031015
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_5 = 2031016
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_5A = 2031017
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_5B = 2031018
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_5C = 2031019
    ASPIRATION_HAZARD_CATEGORY_1 = 2032000
    ASPIRATION_HAZARD_CATEGORY_1A = 2032001
    ASPIRATION_HAZARD_CATEGORY_1B = 2032002
    ASPIRATION_HAZARD_CATEGORY_1C = 2032003
    ASPIRATION_HAZARD_CATEGORY_2 = 2032004
    ASPIRATION_HAZARD_CATEGORY_2A = 2032005
    ASPIRATION_HAZARD_CATEGORY_2B = 2032006
    ASPIRATION_HAZARD_CATEGORY_2C = 2032007
    ASPIRATION_HAZARD_CATEGORY_3 = 2032008
    ASPIRATION_HAZARD_CATEGORY_3A = 2032009
    ASPIRATION_HAZARD_CATEGORY_3B = 2032010
    ASPIRATION_HAZARD_CATEGORY_3C = 2032011
    ASPIRATION_HAZARD_CATEGORY_4 = 2032012
    ASPIRATION_HAZARD_CATEGORY_4A = 2032013
    ASPIRATION_HAZARD_CATEGORY_4B = 2032014
    ASPIRATION_HAZARD_CATEGORY_4C = 2032015
    ASPIRATION_HAZARD_CATEGORY_5 = 2032016
    ASPIRATION_HAZARD_CATEGORY_5A = 2032017
    ASPIRATION_HAZARD_CATEGORY_5B = 2032018
    ASPIRATION_HAZARD_CATEGORY_5C = 2032019
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1 = 2033000
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1A = 2033001
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1B = 2033002
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1C = 2033003
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2 = 2033004
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2A = 2033005
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2B = 2033006
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2C = 2033007
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3 = 2033008
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3A = 2033009
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3B = 2033010
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3C = 2033011
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_4 = 2033012
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_4A = 2033013
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_4B = 2033014
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_4C = 2033015
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_5 = 2033016
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_5A = 2033017
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_5B = 2033018
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_5C = 2033019
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1 = 2034000
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1A = 2034001
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1B = 2034002
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1C = 2034003
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2 = 2034004
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2A = 2034005
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2B = 2034006
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2C = 2034007
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3 = 2034008
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3A = 2034009
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3B = 2034010
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3C = 2034011
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_4 = 2034012
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_4A = 2034013
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_4B = 2034014
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_4C = 2034015
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_5 = 2034016
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_5A = 2034017
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_5B = 2034018
    HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_5C = 2034019
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1 = 2035000
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1A = 2035001
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1B = 2035002
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1C = 2035003
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2 = 2035004
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2A = 2035005
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2B = 2035006
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2C = 2035007
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3 = 2035008
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3A = 2035009
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3B = 2035010
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3C = 2035011
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_4 = 2035012
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_4A = 2035013
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_4B = 2035014
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_4C = 2035015
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_5 = 2035016
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_5A = 2035017
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_5B = 2035018
    HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_5C = 2035019

    def to_text_jp(self) -> str:
        if self is self.DEFAULT:
            return "分類できない・該当データなし"
        if self is self.NOT_CATEGORIZABLE:
            return "区分外"
        if self is self.EXPLOSIVES_UNSTABLE_EXPLOSIVE:
            return "不安定爆発物 ;不安定爆発物"
        if self is self.EXPLOSIVES_DIVISION1_1:
            return "等級 1.1"
        if self is self.EXPLOSIVES_DIVISION1_2:
            return "等級 1.2"
        if self is self.EXPLOSIVES_DIVISION1_3:
            return "等級 1.3"
        if self is self.EXPLOSIVES_DIVISION1_4:
            return "等級 1.4"
        if self is self.EXPLOSIVES_DIVISION1_5:
            return "等級 1.5"
        if self is self.EXPLOSIVES_DIVISION1_6:
            return "等級 1.6"
        if self is self.FLAMMABLE_GASES_CATEGORY_1:
            return "区分1"
        if self is self.FLAMMABLE_GASES_CATEGORY_1A:
            return "区分1A"
        if self is self.FLAMMABLE_GASES_CATEGORY_1B:
            return "区分1B"
        if self is self.FLAMMABLE_GASES_CATEGORY_1C:
            return "区分1C"
        if self is self.FLAMMABLE_GASES_CATEGORY_2:
            return "区分2"
        if self is self.FLAMMABLE_GASES_CATEGORY_2A:
            return "区分2A"
        if self is self.FLAMMABLE_GASES_CATEGORY_2B:
            return "区分2B"
        if self is self.FLAMMABLE_GASES_CATEGORY_2C:
            return "区分2C"
        if self is self.FLAMMABLE_GASES_CATEGORY_3:
            return "区分3"
        if self is self.FLAMMABLE_GASES_CATEGORY_3A:
            return "区分3A"
        if self is self.FLAMMABLE_GASES_CATEGORY_3B:
            return "区分3B"
        if self is self.FLAMMABLE_GASES_CATEGORY_3C:
            return "区分3C"
        if self is self.FLAMMABLE_GASES_CATEGORY_4:
            return "区分4"
        if self is self.FLAMMABLE_GASES_CATEGORY_5:
            return "区分5"
        if self is self.AEROSOLS_CATEGORY_1:
            return "区分1"
        if self is self.AEROSOLS_CATEGORY_1A:
            return "区分1A"
        if self is self.AEROSOLS_CATEGORY_1B:
            return "区分1B"
        if self is self.AEROSOLS_CATEGORY_1C:
            return "区分1C"
        if self is self.AEROSOLS_CATEGORY_2:
            return "区分2"
        if self is self.AEROSOLS_CATEGORY_2A:
            return "区分2A"
        if self is self.AEROSOLS_CATEGORY_2B:
            return "区分2B"
        if self is self.AEROSOLS_CATEGORY_2C:
            return "区分2C"
        if self is self.AEROSOLS_CATEGORY_3:
            return "区分3"
        if self is self.AEROSOLS_CATEGORY_3A:
            return "区分3A"
        if self is self.AEROSOLS_CATEGORY_3B:
            return "区分3B"
        if self is self.AEROSOLS_CATEGORY_3C:
            return "区分3C"
        if self is self.AEROSOLS_CATEGORY_4:
            return "区分4"
        if self is self.AEROSOLS_CATEGORY_5:
            return "区分5"
        if self is self.OXIDIZING_GASES_CATEGORY_1:
            return "区分1"
        if self is self.OXIDIZING_GASES_CATEGORY_1A:
            return "区分1A"
        if self is self.OXIDIZING_GASES_CATEGORY_1B:
            return "区分1B"
        if self is self.OXIDIZING_GASES_CATEGORY_1C:
            return "区分1C"
        if self is self.OXIDIZING_GASES_CATEGORY_2:
            return "区分2"
        if self is self.OXIDIZING_GASES_CATEGORY_2A:
            return "区分2A"
        if self is self.OXIDIZING_GASES_CATEGORY_2B:
            return "区分2B"
        if self is self.OXIDIZING_GASES_CATEGORY_2C:
            return "区分2C"
        if self is self.OXIDIZING_GASES_CATEGORY_3:
            return "区分3"
        if self is self.OXIDIZING_GASES_CATEGORY_3A:
            return "区分3A"
        if self is self.OXIDIZING_GASES_CATEGORY_3B:
            return "区分3B"
        if self is self.OXIDIZING_GASES_CATEGORY_3C:
            return "区分3C"
        if self is self.OXIDIZING_GASES_CATEGORY_4:
            return "区分4"
        if self is self.OXIDIZING_GASES_CATEGORY_5:
            return "区分5"
        if self is self.GASES_UNDER_PRESSURE_COMPRESSEDGAS:
            return "圧縮ガス"
        if self is self.GASES_UNDER_PRESSURE_LIQUEFIEDGAS:
            return "液化ガス"
        if self is self.GASES_UNDER_PRESSURE_REFRIGERATEDLIQUEFIEDGAS:
            return "深冷液化ガス"
        if self is self.GASES_UNDER_PRESSURE_DISSOLVEDGAS:
            return "溶解ガス"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_1:
            return "Category1"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_1A:
            return "区分1A"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_1B:
            return "区分1B"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_1C:
            return "区分1C"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_2:
            return "区分2"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_2A:
            return "区分2A"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_2B:
            return "区分2B"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_2C:
            return "区分2C"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_3:
            return "区分3"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_3A:
            return "区分3A"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_3B:
            return "区分3B"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_3C:
            return "区分3C"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_4:
            return "区分4"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_5:
            return "区分5"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_1:
            return "Category1"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_1A:
            return "区分1A"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_1B:
            return "区分1B"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_1C:
            return "区分1C"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_2:
            return "区分2"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_2A:
            return "区分2A"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_2B:
            return "区分2B"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_2C:
            return "区分2C"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_3:
            return "区分3"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_3A:
            return "区分3A"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_3B:
            return "区分3B"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_3C:
            return "区分3C"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_4:
            return "区分4"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_5:
            return "区分5"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_A:
            return "タイプ Aタイプ A"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_B:
            return "タイプ Bタイプ B"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_C:
            return "タイプ Cタイプ C"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_D:
            return "タイプ Dタイプ D"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_E:
            return "タイプ Eタイプ E"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_F:
            return "タイプ Fタイプ F"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_G:
            return "タイプ Gタイプ G"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_1:
            return "区分1"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_1A:
            return "区分1A"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_1B:
            return "区分1B"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_1C:
            return "区分1C"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_2:
            return "区分2"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_2A:
            return "区分2A"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_2B:
            return "区分2B"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_2C:
            return "区分2C"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_3:
            return "区分3"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_3A:
            return "区分3A"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_3B:
            return "区分3B"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_3C:
            return "区分3C"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_4:
            return "区分4"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_5:
            return "区分5"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_1:
            return "区分1"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_1A:
            return "区分1A"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_1B:
            return "区分1B"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_1C:
            return "区分1C"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_2:
            return "区分2"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_2A:
            return "区分2A"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_2B:
            return "区分2B"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_2C:
            return "区分2C"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_3:
            return "区分3"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_3A:
            return "区分3A"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_3B:
            return "区分3B"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_3C:
            return "区分3C"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_4:
            return "区分4"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_5:
            return "区分5"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1:
            return "区分1"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1A:
            return "区分1A"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1B:
            return "区分1B"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1C:
            return "区分1C"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2:
            return "区分2"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2A:
            return "区分2A"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2B:
            return "区分2B"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2C:
            return "区分2C"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3:
            return "区分3"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3A:
            return "区分3A"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3B:
            return "区分3B"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3C:
            return "区分3C"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_4:
            return "区分4"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_5:
            return "区分5"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_1:
            return "区分1"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_1A:
            return "区分1A"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_1B:
            return "区分1B"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_1C:
            return "区分1C"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_2:
            return "区分2"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_2A:
            return "区分2A"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_2B:
            return "区分2B"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_2C:
            return "区分2C"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_3:
            return "区分3"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_3A:
            return "区分3A"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_3B:
            return "区分3B"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_3C:
            return "区分3C"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_4:
            return "区分4"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_5:
            return "区分5"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_1:
            return "区分1"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_1A:
            return "区分1A"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_1B:
            return "区分1B"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_1C:
            return "区分1C"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_2:
            return "区分2"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_2A:
            return "区分2A"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_2B:
            return "区分2B"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_2C:
            return "区分2C"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_3:
            return "区分3"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_3A:
            return "区分3A"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_3B:
            return "区分3B"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_3C:
            return "区分3C"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_4:
            return "区分4"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_5:
            return "区分5"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_1:
            return "区分1"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_1A:
            return "区分1A"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_1B:
            return "区分1B"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_1C:
            return "区分1C"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_2:
            return "区分2"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_2A:
            return "区分2A"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_2B:
            return "区分2B"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_2C:
            return "区分2C"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_3:
            return "区分3"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_3A:
            return "区分3A"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_3B:
            return "区分3B"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_3C:
            return "区分3C"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_4:
            return "区分4"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_5:
            return "区分5"
        if self is self.ORGANIC_PEROXIDES_TYPEA:
            return "タイプ Aタイプ A"
        if self is self.ORGANIC_PEROXIDES_TYPEB:
            return "タイプ Bタイプ B"
        if self is self.ORGANIC_PEROXIDES_TYPEC:
            return "タイプ Cタイプ C"
        if self is self.ORGANIC_PEROXIDES_TYPED:
            return "タイプ Dタイプ D"
        if self is self.ORGANIC_PEROXIDES_TYPEE:
            return "タイプ Eタイプ E"
        if self is self.ORGANIC_PEROXIDES_TYPEF:
            return "タイプ Fタイプ F"
        if self is self.ORGANIC_PEROXIDES_TYPEG:
            return "タイプ Gタイプ G"
        if self is self.CORROSIVE_TO_METALS_CATEGORY_1:
            return "区分1"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_1:
            return "区分1"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_1A:
            return "区分1A"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_1B:
            return "区分1B"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_1C:
            return "区分1C"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_2:
            return "区分2"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_2A:
            return "区分2A"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_2B:
            return "区分2B"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_2C:
            return "区分2C"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_3:
            return "区分3"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_3A:
            return "区分3A"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_3B:
            return "区分3B"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_3C:
            return "区分3C"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_4:
            return "区分4"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_5:
            return "区分5"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_1:
            return "区分1"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_1A:
            return "区分1A"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_1B:
            return "区分1B"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_1C:
            return "区分1C"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_2:
            return "区分2"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_2A:
            return "区分2A"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_2B:
            return "区分2B"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_2C:
            return "区分2C"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_3:
            return "区分3"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_3A:
            return "区分3A"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_3B:
            return "区分3B"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_3C:
            return "区分3C"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_4:
            return "区分4"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_5:
            return "区分5"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_1:
            return "区分1"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_1A:
            return "区分1A"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_1B:
            return "区分1B"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_1C:
            return "区分1C"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_2:
            return "区分2"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_2A:
            return "区分2A"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_2B:
            return "区分2B"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_2C:
            return "区分2C"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_3:
            return "区分3"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_3A:
            return "区分3A"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_3B:
            return "区分3B"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_3C:
            return "区分3C"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_4:
            return "区分4"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_5:
            return "区分5"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1:
            return "区分1"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1A:
            return "区分1A"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1B:
            return "区分1B"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1C:
            return "区分1C"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2:
            return "区分2"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2A:
            return "区分2A"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2B:
            return "区分2B"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2C:
            return "区分2C"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3:
            return "区分3"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3A:
            return "区分3A"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3B:
            return "区分3B"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3C:
            return "区分3C"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_4:
            return "区分4"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_5:
            return "区分5"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1:
            return "区分1"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1A:
            return "区分1A"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1B:
            return "区分1B"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1C:
            return "区分1C"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2:
            return "区分2"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2A:
            return "区分2A"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2B:
            return "区分2B"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2C:
            return "区分2C"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3:
            return "区分3"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3A:
            return "区分3A"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3B:
            return "区分3B"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3C:
            return "区分3C"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_4:
            return "区分4"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_5:
            return "区分5"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1:
            return "区分1"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1A:
            return "区分1A"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1B:
            return "区分1B"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1C:
            return "区分1C"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2:
            return "区分2"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2A:
            return "区分2A"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2B:
            return "区分2B"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2C:
            return "区分2C"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3:
            return "区分3"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3A:
            return "区分3A"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3B:
            return "区分3B"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3C:
            return "区分3C"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_4:
            return "区分4"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_5:
            return "区分5"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1:
            return "区分1"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1A:
            return "区分1A"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1B:
            return "区分1B"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1C:
            return "区分1C"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2:
            return "区分2"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2A:
            return "区分2A"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2B:
            return "区分2B"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2C:
            return "区分2C"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3:
            return "区分3"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3A:
            return "区分3A"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3B:
            return "区分3B"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3C:
            return "区分3C"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_4:
            return "区分4"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_5:
            return "区分5"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_1:
            return "区分1"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_1A:
            return "区分1A"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_1B:
            return "区分1B"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_1C:
            return "区分1C"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_2:
            return "区分2"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_2A:
            return "区分2A"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_2B:
            return "区分2B"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_2C:
            return "区分2C"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_3:
            return "区分3"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_3A:
            return "区分3A"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_3B:
            return "区分3B"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_3C:
            return "区分3C"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_4:
            return "区分4"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_5:
            return "区分5"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_1:
            return "区分1"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_1A:
            return "区分1A"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_1B:
            return "区分1B"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_1C:
            return "区分1C"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_2:
            return "区分2"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_2A:
            return "区分2A"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_2B:
            return "区分2B"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_2C:
            return "区分2C"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_3:
            return "区分3"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_3A:
            return "区分3A"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_3B:
            return "区分3B"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_3C:
            return "区分3C"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_4:
            return "区分4"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_5:
            return "区分5"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_1:
            return "区分1"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_1A:
            return "区分1A"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_1B:
            return "区分1B"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_1C:
            return "区分1C"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_2:
            return "区分2"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_2A:
            return "区分2A"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_2B:
            return "区分2B"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_2C:
            return "区分2C"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_3:
            return "区分3"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_3A:
            return "区分3A"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_3B:
            return "区分3B"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_3C:
            return "区分3C"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_4:
            return "区分4"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_5:
            return "区分5"
        if self is self.SKIN_SENSITIZATION_CATEGORY_1:
            return "区分1"
        if self is self.SKIN_SENSITIZATION_CATEGORY_1A:
            return "区分1A"
        if self is self.SKIN_SENSITIZATION_CATEGORY_1B:
            return "区分1B"
        if self is self.SKIN_SENSITIZATION_CATEGORY_1C:
            return "区分1C"
        if self is self.SKIN_SENSITIZATION_CATEGORY_2:
            return "区分2"
        if self is self.SKIN_SENSITIZATION_CATEGORY_2A:
            return "区分2A"
        if self is self.SKIN_SENSITIZATION_CATEGORY_2B:
            return "区分2B"
        if self is self.SKIN_SENSITIZATION_CATEGORY_2C:
            return "区分2C"
        if self is self.SKIN_SENSITIZATION_CATEGORY_3:
            return "区分3"
        if self is self.SKIN_SENSITIZATION_CATEGORY_3A:
            return "区分3A"
        if self is self.SKIN_SENSITIZATION_CATEGORY_3B:
            return "区分3B"
        if self is self.SKIN_SENSITIZATION_CATEGORY_3C:
            return "区分3C"
        if self is self.SKIN_SENSITIZATION_CATEGORY_4:
            return "区分4"
        if self is self.SKIN_SENSITIZATION_CATEGORY_5:
            return "区分5"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_1:
            return "区分1"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_1A:
            return "区分1A"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_1B:
            return "区分1B"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_1C:
            return "区分1C"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_2:
            return "区分2"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_2A:
            return "区分2A"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_2B:
            return "区分2B"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_2C:
            return "区分2C"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_3:
            return "区分3"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_3A:
            return "区分3A"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_3B:
            return "区分3B"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_3C:
            return "区分3C"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_4:
            return "区分4"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_5:
            return "区分5"
        if self is self.CARCINOGENICITY_CATEGORY_1:
            return "区分1"
        if self is self.CARCINOGENICITY_CATEGORY_1A:
            return "区分1A"
        if self is self.CARCINOGENICITY_CATEGORY_1B:
            return "区分1B"
        if self is self.CARCINOGENICITY_CATEGORY_1C:
            return "区分1C"
        if self is self.CARCINOGENICITY_CATEGORY_2:
            return "区分2"
        if self is self.CARCINOGENICITY_CATEGORY_2A:
            return "区分2A"
        if self is self.CARCINOGENICITY_CATEGORY_2B:
            return "区分2B"
        if self is self.CARCINOGENICITY_CATEGORY_2C:
            return "区分2C"
        if self is self.CARCINOGENICITY_CATEGORY_3:
            return "区分3"
        if self is self.CARCINOGENICITY_CATEGORY_3A:
            return "区分3A"
        if self is self.CARCINOGENICITY_CATEGORY_3B:
            return "区分3B"
        if self is self.CARCINOGENICITY_CATEGORY_3C:
            return "区分3C"
        if self is self.CARCINOGENICITY_CATEGORY_4:
            return "区分4"
        if self is self.CARCINOGENICITY_CATEGORY_5:
            return "区分5"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_1:
            return "区分1"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_1A:
            return "区分1A"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_1B:
            return "区分1B"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_1C:
            return "区分1C"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_2:
            return "区分2"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_2A:
            return "区分2A"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_2B:
            return "区分2B"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_2C:
            return "区分2C"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_3:
            return "区分3"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_3A:
            return "区分3A"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_3B:
            return "区分3B"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_3C:
            return "区分3C"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_4:
            return "区分4"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_5:
            return "区分5"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_ADDITIONAL:
            return "追加区分"
        if self is self.REPRODUCTIVE_TOXICITY_NOT_CATEGORY_ADDITIONAL:
            return "追加区分に該当しない"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1:   # noqa E501
            return "区分1"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1A:  # noqa E501
            return "区分1A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1B:  # noqa E501
            return "区分1B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1C:  # noqa E501
            return "区分1C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2:  # noqa E501
            return "区分2"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2A:  # noqa E501
            return "区分2A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2B:  # noqa E501
            return "区分2B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2C:  # noqa E501
            return "区分2C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3:  # noqa E501
            return "区分3"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3A:  # noqa E501
            return "区分3A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3B:  # noqa E501
            return "区分3B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3C:  # noqa E501
            return "区分3C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_4:  # noqa E501
            return "区分4"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_5:  # noqa E501
            return "区分5"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1:  # noqa E501
            return "区分1"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1A:  # noqa E501
            return "区分1A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1B:  # noqa E501
            return "区分1B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1C:  # noqa E501
            return "区分1C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2:  # noqa E501
            return "区分2"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2A:  # noqa E501
            return "区分2A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2B:  # noqa E501
            return "区分2B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2C:  # noqa E501
            return "区分2C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3:  # noqa E501
            return "区分3"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3A:  # noqa E501
            return "区分3A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3B:  # noqa E501
            return "区分3B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3C:  # noqa E501
            return "区分3C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_4:  # noqa E501
            return "区分4"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_5:  # noqa E501
            return "区分5"
        if self is self.ASPIRATION_HAZARD_CATEGORY_1:
            return "区分1"
        if self is self.ASPIRATION_HAZARD_CATEGORY_1A:
            return "区分1A"
        if self is self.ASPIRATION_HAZARD_CATEGORY_1B:
            return "区分1B"
        if self is self.ASPIRATION_HAZARD_CATEGORY_1C:
            return "区分1C"
        if self is self.ASPIRATION_HAZARD_CATEGORY_2:
            return "区分2"
        if self is self.ASPIRATION_HAZARD_CATEGORY_2A:
            return "区分2A"
        if self is self.ASPIRATION_HAZARD_CATEGORY_2B:
            return "区分2B"
        if self is self.ASPIRATION_HAZARD_CATEGORY_2C:
            return "区分2C"
        if self is self.ASPIRATION_HAZARD_CATEGORY_3:
            return "区分3"
        if self is self.ASPIRATION_HAZARD_CATEGORY_3A:
            return "区分3A"
        if self is self.ASPIRATION_HAZARD_CATEGORY_3B:
            return "区分3B"
        if self is self.ASPIRATION_HAZARD_CATEGORY_3C:
            return "区分3C"
        if self is self.ASPIRATION_HAZARD_CATEGORY_4:
            return "区分4"
        if self is self.ASPIRATION_HAZARD_CATEGORY_5:
            return "区分5"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1:
            return "区分1"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1A:
            return "区分1A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1B:
            return "区分1B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1C:
            return "区分1C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2:
            return "区分2"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2A:
            return "区分2A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2B:
            return "区分2B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2C:
            return "区分2C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3:
            return "区分3"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3A:
            return "区分3A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3B:
            return "区分3B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3C:
            return "区分3C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_4:
            return "区分4"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_5:
            return "区分5"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1:  # noqa E501
            return "区分1"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1A:  # noqa E501
            return "区分1A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1B:  # noqa E501
            return "区分1B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1C:  # noqa E501
            return "区分1C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2:  # noqa E501
            return "区分2"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2A:  # noqa E501
            return "区分2A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2B:  # noqa E501
            return "区分2B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2C:  # noqa E501
            return "区分2C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3:  # noqa E501
            return "区分3"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3A:  # noqa E501
            return "区分3A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3B:  # noqa E501
            return "区分3B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3C:  # noqa E501
            return "区分3C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_4:  # noqa E501
            return "区分4"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_5:  # noqa E501
            return "区分5"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1:
            return "区分1"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1A:
            return "区分1A"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1B:
            return "区分1B"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1C:
            return "区分1C"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2:
            return "区分2"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2A:
            return "区分2A"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2B:
            return "区分2B"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2C:
            return "区分2C"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3:
            return "区分3"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3A:
            return "区分3A"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3B:
            return "区分3B"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3C:
            return "区分3C"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_4:
            return "区分4"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_5:
            return "区分5"
        return ""

    def to_text_en(self) -> str:
        if self is self.DEFAULT:
            return "Classification not possible (No data)"
        if self is self.NOT_CATEGORIZABLE:
            return "Not classified"
        if self is self.EXPLOSIVES_UNSTABLE_EXPLOSIVE:
            return "Unstable Explosive"
        if self is self.EXPLOSIVES_DIVISION1_1:
            return "Division 1.1"
        if self is self.EXPLOSIVES_DIVISION1_2:
            return "Division 1.2"
        if self is self.EXPLOSIVES_DIVISION1_3:
            return "Division 1.3"
        if self is self.EXPLOSIVES_DIVISION1_4:
            return "Division 1.4"
        if self is self.EXPLOSIVES_DIVISION1_5:
            return "Division 1.5"
        if self is self.EXPLOSIVES_DIVISION1_6:
            return "Division 1.6"
        if self is self.FLAMMABLE_GASES_CATEGORY_1:
            return "Category1"
        if self is self.FLAMMABLE_GASES_CATEGORY_1A:
            return "Category1A"
        if self is self.FLAMMABLE_GASES_CATEGORY_1B:
            return "Category1B"
        if self is self.FLAMMABLE_GASES_CATEGORY_1C:
            return "Category1C"
        if self is self.FLAMMABLE_GASES_CATEGORY_2:
            return "Category2"
        if self is self.FLAMMABLE_GASES_CATEGORY_2A:
            return "Category2A"
        if self is self.FLAMMABLE_GASES_CATEGORY_2B:
            return "Category2B"
        if self is self.FLAMMABLE_GASES_CATEGORY_2C:
            return "Category2C"
        if self is self.FLAMMABLE_GASES_CATEGORY_3:
            return "Category3"
        if self is self.FLAMMABLE_GASES_CATEGORY_3A:
            return "Category3A"
        if self is self.FLAMMABLE_GASES_CATEGORY_3B:
            return "Category3B"
        if self is self.FLAMMABLE_GASES_CATEGORY_3C:
            return "Category3C"
        if self is self.FLAMMABLE_GASES_CATEGORY_4:
            return "Category4"
        if self is self.FLAMMABLE_GASES_CATEGORY_5:
            return "Category5"
        if self is self.AEROSOLS_CATEGORY_1:
            return "Category1"
        if self is self.AEROSOLS_CATEGORY_1A:
            return "Category1A"
        if self is self.AEROSOLS_CATEGORY_1B:
            return "Category1B"
        if self is self.AEROSOLS_CATEGORY_1C:
            return "Category1C"
        if self is self.AEROSOLS_CATEGORY_2:
            return "Category2"
        if self is self.AEROSOLS_CATEGORY_2A:
            return "Category2A"
        if self is self.AEROSOLS_CATEGORY_2B:
            return "Category2B"
        if self is self.AEROSOLS_CATEGORY_2C:
            return "Category2C"
        if self is self.AEROSOLS_CATEGORY_3:
            return "Category3"
        if self is self.AEROSOLS_CATEGORY_3A:
            return "Category3A"
        if self is self.AEROSOLS_CATEGORY_3B:
            return "Category3B"
        if self is self.AEROSOLS_CATEGORY_3C:
            return "Category3C"
        if self is self.AEROSOLS_CATEGORY_4:
            return "Category4"
        if self is self.AEROSOLS_CATEGORY_5:
            return "Category5"
        if self is self.OXIDIZING_GASES_CATEGORY_1:
            return "Category1"
        if self is self.OXIDIZING_GASES_CATEGORY_1A:
            return "Category1A"
        if self is self.OXIDIZING_GASES_CATEGORY_1B:
            return "Category1B"
        if self is self.OXIDIZING_GASES_CATEGORY_1C:
            return "Category1C"
        if self is self.OXIDIZING_GASES_CATEGORY_2:
            return "Category2"
        if self is self.OXIDIZING_GASES_CATEGORY_2A:
            return "Category2A"
        if self is self.OXIDIZING_GASES_CATEGORY_2B:
            return "Category2B"
        if self is self.OXIDIZING_GASES_CATEGORY_2C:
            return "Category2C"
        if self is self.OXIDIZING_GASES_CATEGORY_3:
            return "Category3"
        if self is self.OXIDIZING_GASES_CATEGORY_3A:
            return "Category3A"
        if self is self.OXIDIZING_GASES_CATEGORY_3B:
            return "Category3B"
        if self is self.OXIDIZING_GASES_CATEGORY_3C:
            return "Category3C"
        if self is self.OXIDIZING_GASES_CATEGORY_4:
            return "Category4"
        if self is self.OXIDIZING_GASES_CATEGORY_5:
            return "Category5"
        if self is self.GASES_UNDER_PRESSURE_COMPRESSEDGAS:
            return "Compressed gas"
        if self is self.GASES_UNDER_PRESSURE_LIQUEFIEDGAS:
            return "Liquefied gas"
        if self is self.GASES_UNDER_PRESSURE_REFRIGERATEDLIQUEFIEDGAS:
            return "Refrigerated liquefied gas"
        if self is self.GASES_UNDER_PRESSURE_DISSOLVEDGAS:
            return "Dissolved gas"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_1:
            return "Category1"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_1A:
            return "Category1A"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_1B:
            return "Category1B"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_1C:
            return "Category1C"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_2:
            return "Category2"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_2A:
            return "Category2A"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_2B:
            return "Category2B"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_2C:
            return "Category2C"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_3:
            return "Category3"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_3A:
            return "Category3A"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_3B:
            return "Category3B"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_3C:
            return "Category3C"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_4:
            return "Category4"
        if self is self.FLAMMABLE_LIQUIDS_CATEGORY_5:
            return "Category5"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_1:
            return "Category1"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_1A:
            return "Category1A"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_1B:
            return "Category1B"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_1C:
            return "Category1C"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_2:
            return "Category2"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_2A:
            return "Category2A"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_2B:
            return "Category2B"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_2C:
            return "Category2C"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_3:
            return "Category3"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_3A:
            return "Category3A"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_3B:
            return "Category3B"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_3C:
            return "Category3C"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_4:
            return "Category4"
        if self is self.FLAMMABLE_SOLIDS_CATEGORY_5:
            return "Category5"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_A:
            return "TypeA"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_B:
            return "TypeB"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_C:
            return "TypeC"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_D:
            return "TypeD"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_E:
            return "TypeE"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_F:
            return "TypeF"
        if self is self.SELF_REACTIVE_SUBSTANCES_AND_MIXTURES_TYPE_G:
            return "TypeG"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_1:
            return "Category1"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_1A:
            return "Category1A"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_1B:
            return "Category1B"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_1C:
            return "Category1C"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_2:
            return "Category2"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_2A:
            return "Category2A"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_2B:
            return "Category2B"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_2C:
            return "Category2C"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_3:
            return "Category3"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_3A:
            return "Category3A"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_3B:
            return "Category3B"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_3C:
            return "Category3C"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_4:
            return "Category4"
        if self is self.PYROPHORIC_LIQUIDS_CATEGORY_5:
            return "Category5"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_1:
            return "Category1"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_1A:
            return "Category1A"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_1B:
            return "Category1B"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_1C:
            return "Category1C"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_2:
            return "Category2"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_2A:
            return "Category2A"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_2B:
            return "Category2B"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_2C:
            return "Category2C"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_3:
            return "Category3"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_3A:
            return "Category3A"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_3B:
            return "Category3B"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_3C:
            return "Category3C"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_4:
            return "Category4"
        if self is self.PYROPHORIC_SOLIDS_CATEGORY_5:
            return "Category5"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1:
            return "Category1"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1A:
            return "Category1A"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1B:
            return "Category1B"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_1C:
            return "Category1C"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2:
            return "Category2"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2A:
            return "Category2A"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2B:
            return "Category2B"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_2C:
            return "Category2C"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3:
            return "Category3"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3A:
            return "Category3A"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3B:
            return "Category3B"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_3C:
            return "Category3C"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_4:
            return "Category4"
        if self is self.SELF_HEATING_SUBSTANCES_AND_MIXTURES_CATEGORY_5:
            return "Category5"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_1:
            return "Category1"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_1A:
            return "Category1A"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_1B:
            return "Category1B"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_1C:
            return "Category1C"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_2:
            return "Category2"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_2A:
            return "Category2A"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_2B:
            return "Category2B"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_2C:
            return "Category2C"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_3:
            return "Category3"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_3A:
            return "Category3A"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_3B:
            return "Category3B"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_3C:
            return "Category3C"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_4:
            return "Category4"
        if self is self.SUBSTANCES_AND_MIXTURES_CATEGORY_5:
            return "Category5"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_1:
            return "Category1"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_1A:
            return "Category1A"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_1B:
            return "Category1B"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_1C:
            return "Category1C"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_2:
            return "Category2"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_2A:
            return "Category2A"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_2B:
            return "Category2B"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_2C:
            return "Category2C"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_3:
            return "Category3"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_3A:
            return "Category3A"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_3B:
            return "Category3B"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_3C:
            return "Category3C"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_4:
            return "Category4"
        if self is self.OXIDIZING_LIQUIDS_CATEGORY_5:
            return "Category5"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_1:
            return "Category1"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_1A:
            return "Category1A"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_1B:
            return "Category1B"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_1C:
            return "Category1C"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_2:
            return "Category2"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_2A:
            return "Category2A"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_2B:
            return "Category2B"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_2C:
            return "Category2C"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_3:
            return "Category3"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_3A:
            return "Category3A"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_3B:
            return "Category3B"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_3C:
            return "Category3C"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_4:
            return "Category4"
        if self is self.OXIDIZING_SOLIDS_CATEGORY_5:
            return "Category5"
        if self is self.ORGANIC_PEROXIDES_TYPEA:
            return "TypeA"
        if self is self.ORGANIC_PEROXIDES_TYPEB:
            return "TypeB"
        if self is self.ORGANIC_PEROXIDES_TYPEC:
            return "TypeC"
        if self is self.ORGANIC_PEROXIDES_TYPED:
            return "TypeD"
        if self is self.ORGANIC_PEROXIDES_TYPEE:
            return "TypeE"
        if self is self.ORGANIC_PEROXIDES_TYPEF:
            return "TypeF"
        if self is self.ORGANIC_PEROXIDES_TYPEG:
            return "TypeG"
        if self is self.CORROSIVE_TO_METALS_CATEGORY_1:
            return "Category1"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_1:
            return "Category1"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_1A:
            return "Category1A"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_1B:
            return "Category1B"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_1C:
            return "Category1C"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_2:
            return "Category2"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_2A:
            return "Category2A"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_2B:
            return "Category2B"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_2C:
            return "Category2C"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_3:
            return "Category3"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_3A:
            return "Category3A"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_3B:
            return "Category3B"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_3C:
            return "Category3C"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_4:
            return "Category4"
        if self is self.DESENSITIZED_EXPLOSIVES_CATEGORY_5:
            return "Category5"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_1:
            return "Category1"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_1A:
            return "Category1A"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_1B:
            return "Category1B"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_1C:
            return "Category1C"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_2:
            return "Category2"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_2A:
            return "Category2A"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_2B:
            return "Category2B"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_2C:
            return "Category2C"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_3:
            return "Category3"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_3A:
            return "Category3A"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_3B:
            return "Category3B"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_3C:
            return "Category3C"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_4:
            return "Category4"
        if self is self.ACUTE_TOXICITY_ORAL_CATEGORY_5:
            return "Category5"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_1:
            return "Category1"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_1A:
            return "Category1A"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_1B:
            return "Category1B"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_1C:
            return "Category1C"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_2:
            return "Category2"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_2A:
            return "Category2A"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_2B:
            return "Category2B"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_2C:
            return "Category2C"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_3:
            return "Category3"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_3A:
            return "Category3A"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_3B:
            return "Category3B"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_3C:
            return "Category3C"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_4:
            return "Category4"
        if self is self.ACUTE_TOXICITY_DERMAL_CATEGORY_5:
            return "Category5"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1:
            return "Category1"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1A:
            return "Category1A"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1B:
            return "Category1B"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_1C:
            return "Category1C"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2:
            return "Category2"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2A:
            return "Category2A"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2B:
            return "Category2B"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_2C:
            return "Category2C"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3:
            return "Category3"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3A:
            return "Category3A"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3B:
            return "Category3B"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_3C:
            return "Category3C"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_4:
            return "Category4"
        if self is self.ACUTE_TOXICITY_INHALATION_GASES_CATEGORY_5:
            return "Category5"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1:
            return "Category1"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1A:
            return "Category1A"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1B:
            return "Category1B"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_1C:
            return "Category1C"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2:
            return "Category2"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2A:
            return "Category2A"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2B:
            return "Category2B"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_2C:
            return "Category2C"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3:
            return "Category3"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3A:
            return "Category3A"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3B:
            return "Category3B"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_3C:
            return "Category3C"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_4:
            return "Category4"
        if self is self.ACUTE_TOXICITY_INHALATION_VAPOURS_CATEGORY_5:
            return "Category5"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1:
            return "Category1"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1A:
            return "Category1A"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1B:
            return "Category1B"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_1C:
            return "Category1C"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2:
            return "Category2"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2A:
            return "Category2A"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2B:
            return "Category2B"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_2C:
            return "Category2C"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3:
            return "Category3"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3A:
            return "Category3A"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3B:
            return "Category3B"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_3C:
            return "Category3C"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_4:
            return "Category4"
        if self is self.ACUTE_TOXICITY_INHALATION_DUSTS_CATEGORY_5:
            return "Category5"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1:
            return "Category1"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1A:
            return "Category1A"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1B:
            return "Category1B"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_1C:
            return "Category1C"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2:
            return "Category2"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2A:
            return "Category2A"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2B:
            return "Category2B"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_2C:
            return "Category2C"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3:
            return "Category3"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3A:
            return "Category3A"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3B:
            return "Category3B"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_3C:
            return "Category3C"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_4:
            return "Category4"
        if self is self.ACUTE_TOXICITY_INHALATION_MISTS_CATEGORY_5:
            return "Category5"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_1:
            return "Category1"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_1A:
            return "Category1A"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_1B:
            return "Category1B"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_1C:
            return "Category1C"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_2:
            return "Category2"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_2A:
            return "Category2A"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_2B:
            return "Category2B"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_2C:
            return "Category2C"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_3:
            return "Category3"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_3A:
            return "Category3A"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_3B:
            return "Category3B"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_3C:
            return "Category3C"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_4:
            return "Category4"
        if self is self.SKIN_CORROSION_IRRITATION_CATEGORY_5:
            return "Category5"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_1:
            return "Category1"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_1A:
            return "Category1A"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_1B:
            return "Category1B"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_1C:
            return "Category1C"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_2:
            return "Category2"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_2A:
            return "Category2A"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_2B:
            return "Category2B"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_2C:
            return "Category2C"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_3:
            return "Category3"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_3A:
            return "Category3A"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_3B:
            return "Category3B"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_3C:
            return "Category3C"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_4:
            return "Category4"
        if self is self.SERIOUS_EYE_DAMAGE_CATEGORY_5:
            return "Category5"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_1:
            return "Category1"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_1A:
            return "Category1A"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_1B:
            return "Category1B"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_1C:
            return "Category1C"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_2:
            return "Category2"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_2A:
            return "Category2A"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_2B:
            return "Category2B"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_2C:
            return "Category2C"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_3:
            return "Category3"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_3A:
            return "Category3A"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_3B:
            return "Category3B"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_3C:
            return "Category3C"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_4:
            return "Category4"
        if self is self.RESPIRATORY_SENSITIZATION_CATEGORY_5:
            return "Category5"
        if self is self.SKIN_SENSITIZATION_CATEGORY_1:
            return "Category1"
        if self is self.SKIN_SENSITIZATION_CATEGORY_1A:
            return "Category1A"
        if self is self.SKIN_SENSITIZATION_CATEGORY_1B:
            return "Category1B"
        if self is self.SKIN_SENSITIZATION_CATEGORY_1C:
            return "Category1C"
        if self is self.SKIN_SENSITIZATION_CATEGORY_2:
            return "Category2"
        if self is self.SKIN_SENSITIZATION_CATEGORY_2A:
            return "Category2A"
        if self is self.SKIN_SENSITIZATION_CATEGORY_2B:
            return "Category2B"
        if self is self.SKIN_SENSITIZATION_CATEGORY_2C:
            return "Category2C"
        if self is self.SKIN_SENSITIZATION_CATEGORY_3:
            return "Category3"
        if self is self.SKIN_SENSITIZATION_CATEGORY_3A:
            return "Category3A"
        if self is self.SKIN_SENSITIZATION_CATEGORY_3B:
            return "Category3B"
        if self is self.SKIN_SENSITIZATION_CATEGORY_3C:
            return "Category3C"
        if self is self.SKIN_SENSITIZATION_CATEGORY_4:
            return "Category4"
        if self is self.SKIN_SENSITIZATION_CATEGORY_5:
            return "Category5"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_1:
            return "Category1"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_1A:
            return "Category1A"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_1B:
            return "Category1B"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_1C:
            return "Category1C"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_2:
            return "Category2"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_2A:
            return "Category2A"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_2B:
            return "Category2B"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_2C:
            return "Category2C"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_3:
            return "Category3"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_3A:
            return "Category3A"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_3B:
            return "Category3B"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_3C:
            return "Category3C"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_4:
            return "Category4"
        if self is self.GERM_CELL_MUTAGENICITY_CATEGORY_5:
            return "Category5"
        if self is self.CARCINOGENICITY_CATEGORY_1:
            return "Category1"
        if self is self.CARCINOGENICITY_CATEGORY_1A:
            return "Category1A"
        if self is self.CARCINOGENICITY_CATEGORY_1B:
            return "Category1B"
        if self is self.CARCINOGENICITY_CATEGORY_1C:
            return "Category1C"
        if self is self.CARCINOGENICITY_CATEGORY_2:
            return "Category2"
        if self is self.CARCINOGENICITY_CATEGORY_2A:
            return "Category2A"
        if self is self.CARCINOGENICITY_CATEGORY_2B:
            return "Category2B"
        if self is self.CARCINOGENICITY_CATEGORY_2C:
            return "Category2C"
        if self is self.CARCINOGENICITY_CATEGORY_3:
            return "Category3"
        if self is self.CARCINOGENICITY_CATEGORY_3A:
            return "Category3A"
        if self is self.CARCINOGENICITY_CATEGORY_3B:
            return "Category3B"
        if self is self.CARCINOGENICITY_CATEGORY_3C:
            return "Category3C"
        if self is self.CARCINOGENICITY_CATEGORY_4:
            return "Category4"
        if self is self.CARCINOGENICITY_CATEGORY_5:
            return "Category5"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_1:
            return "Category1"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_1A:
            return "Category1A"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_1B:
            return "Category1B"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_1C:
            return "Category1C"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_2:
            return "Category2"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_2A:
            return "Category2A"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_2B:
            return "Category2B"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_2C:
            return "Category2C"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_3:
            return "Category3"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_3A:
            return "Category3A"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_3B:
            return "Category3B"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_3C:
            return "Category3C"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_4:
            return "Category4"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_5:
            return "Category5"
        if self is self.REPRODUCTIVE_TOXICITY_CATEGORY_ADDITIONAL:
            return "Additional Category"
        if self is self.REPRODUCTIVE_TOXICITY_NOT_CATEGORY_ADDITIONAL:
            return "Not Additional Category"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1:  # noqa E501
            return "Category1"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1A:  # noqa E501
            return "Category1A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1B:  # noqa E501
            return "Category1B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_1C:  # noqa E501
            return "Category1C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2:  # noqa E501
            return "Category2"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2A:  # noqa E501
            return "Category2A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2B:  # noqa E501
            return "Category2B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_2C:  # noqa E501
            return "Category2C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3:  # noqa E501
            return "Category3"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3A:  # noqa E501
            return "Category3A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3B:  # noqa E501
            return "Category3B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_3C:  # noqa E501
            return "Category3C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_4:  # noqa E501
            return "Category4"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CATEGORY_5:  # noqa E501
            return "Category5"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1:  # noqa E501
            return "Category1"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1A:  # noqa E501
            return "Category1A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1B:  # noqa E501
            return "Category1B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_1C:  # noqa E501
            return "Category1C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2:  # noqa E501
            return "Category2"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2A:  # noqa E501
            return "Category2A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2B:  # noqa E501
            return "Category2B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_2C:  # noqa E501
            return "Category2C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3:  # noqa E501
            return "Category3"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3A:  # noqa E501
            return "Category3A"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3B:  # noqa E501
            return "Category3B"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_3C:  # noqa E501
            return "Category3C"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_4:  # noqa E501
            return "Category4"
        if self is self.SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CATEGORY_5:  # noqa E501
            return "Category5"
        if self is self.ASPIRATION_HAZARD_CATEGORY_1:
            return "Category1"
        if self is self.ASPIRATION_HAZARD_CATEGORY_1A:
            return "Category1A"
        if self is self.ASPIRATION_HAZARD_CATEGORY_1B:
            return "Category1B"
        if self is self.ASPIRATION_HAZARD_CATEGORY_1C:
            return "Category1C"
        if self is self.ASPIRATION_HAZARD_CATEGORY_2:
            return "Category2"
        if self is self.ASPIRATION_HAZARD_CATEGORY_2A:
            return "Category2A"
        if self is self.ASPIRATION_HAZARD_CATEGORY_2B:
            return "Category2B"
        if self is self.ASPIRATION_HAZARD_CATEGORY_2C:
            return "Category2C"
        if self is self.ASPIRATION_HAZARD_CATEGORY_3:
            return "Category3"
        if self is self.ASPIRATION_HAZARD_CATEGORY_3A:
            return "Category3A"
        if self is self.ASPIRATION_HAZARD_CATEGORY_3B:
            return "Category3B"
        if self is self.ASPIRATION_HAZARD_CATEGORY_3C:
            return "Category3C"
        if self is self.ASPIRATION_HAZARD_CATEGORY_4:
            return "Category4"
        if self is self.ASPIRATION_HAZARD_CATEGORY_5:
            return "Category5"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1:
            return "Category1"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1A:
            return "Category1A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1B:
            return "Category1B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_1C:
            return "Category1C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2:
            return "Category2"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2A:
            return "Category2A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2B:
            return "Category2B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_2C:
            return "Category2C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3:
            return "Category3"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3A:
            return "Category3A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3B:
            return "Category3B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_3C:
            return "Category3C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_4:
            return "Category4"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_ACUTE_CATEGORY_5:
            return "Category5"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1:  # noqa E501
            return "Category1"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1A:  # noqa E501
            return "Category1A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1B:  # noqa E501
            return "Category1B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_1C:  # noqa E501
            return "Category1C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2:  # noqa E501
            return "Category2"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2A:  # noqa E501
            return "Category2A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2B:  # noqa E501
            return "Category2B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_2C:  # noqa E501
            return "Category2C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3:  # noqa E501
            return "Category3"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3A:  # noqa E501
            return "Category3A"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3B:  # noqa E501
            return "Category3B"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_3C:  # noqa E501
            return "Category3C"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_4:  # noqa E501
            return "Category4"
        if self is self.HAZARDOUS_TO_THE_AQUATIC_ENVIRONMENT_LONG_TERM_CATEGORY_5:  # noqa E501
            return "Category5"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1:
            return "Category1"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1A:
            return "Category1A"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1B:
            return "Category1B"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_1C:
            return "Category1C"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2:
            return "Category2"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2A:
            return "Category2A"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2B:
            return "Category2B"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_2C:
            return "Category2C"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3:
            return "Category3"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3A:
            return "Category3A"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3B:
            return "Category3B"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_3C:
            return "Category3C"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_4:
            return "Category4"
        if self is self.HAZARDOUS_TO_THE_OZONE_LAYER_CATEGORY_5:
            return "Category5"
        return ""


class Section2GHSHazardId(IntEnum):
    DEFAULT = 0  # noqa E501
    REPRODUCTIVE_TOXICITY_EFFECTS_ON_OR_THROUGH_LACTATION = 3029000  # noqa E501
    REPRODUCTIVE_TOXICITY_MALFORMATIONS = 3029001  # noqa E501
    REPRODUCTIVE_TOXICITY_WEIGHT_LOSS = 3029002  # noqa E501
    REPRODUCTIVE_TOXICITY_HYDROCEPHALUS = 3029003  # noqa E501
    REPRODUCTIVE_TOXICITY_OSSIFICATION_DELAY = 3029004  # noqa E501
    REPRODUCTIVE_TOXICITY_DEVELOPMENTAL_EFFECTS = 3029005  # noqa E501
    REPRODUCTIVE_TOXICITY_ADVERSE_EFFECTS_ON_FERTILITY_OR_FETUS = 3029006  # noqa E501
    REPRODUCTIVE_TOXICITY_SUSPECTED_ADVERSE_EFFECTS_ON_FERTILITY_OR_FETUS = 3029007  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_RESPIRATORY_TRACT_IRRITATION = 3030000  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_ANESTHETIC_PROPERTIES = 3030001  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_ANESTHETIC_EFFECTS = 3030002  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_ANESTHETIC_EFFECT = 3030003  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_MAY_CAUSE_DROWSINESS_OR_DIZZINESS = 3030004  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_RESPIRATORY_SYSTEM = 3030005  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_RESPIRATORY_TRACT = 3030006  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BRONCHIAL = 3030007  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_AIRWAY = 3030008  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_UPPER_AIRWAY = 3030009  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_NASAL_CAVITY = 3030010  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_NASAL_MUCOSA = 3030011  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_NASOPHARYNX = 3030012  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_NASAL_TISSUE = 3030013  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_LOWER_AIRWAY = 3030014  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_LARYNX = 3030015  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_TRACHEA = 3030016  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_LUNG = 3030017  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_PNEUMOCONIOSIS = 3030018  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BRAIN = 3030019  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SPINAL_CORD = 3030020  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_NERVOUS = 3030021  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_NERVOUS_SYSTEM = 3030022  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CENTRAL_NERVOUS_SYSTEM = 3030023  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CRANIAL_NERVOUS_SYSTEM = 3030024  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_OPTIC_NERVOUS_SYSTEM = 3030025  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_PERIPHERAL_NERVOUS_SYSTEM = 3030026  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_AUTONOMIC_NERVOUS_SYSTEM = 3030027  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_MOTOR_NERVE = 3030028  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SENSORY_ORGAN = 3030029  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_VISUAL_SYSTEM = 3030030  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_EYE = 3030031  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_AMPHIBLESTRODE = 3030032  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_EARING = 3030033  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_AUDITORY_SYSTEM = 3030034  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BLOOD_SYSTEM = 3030035  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BLOOD_COAGULATION_SYSTEM = 3030036  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_HEMATOPOIETIC_SYSTEM = 3030037  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BLOOD = 3030038  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BONE_MARROW = 3030039  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_LYMPHATIC_SYSTEM = 3030040  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_LYMPH_NODE = 3030041  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_MESENTERIC_LYMPH_NODES = 3030042  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_THYMUS = 3030043  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SPLEEN = 3030044  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_IMMUNE_SYSTEM = 3030045  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CIRCULATORY_SYSTEM = 3030046  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_HEART = 3030047  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CARDIOVASCULAR_SYSTEM = 3030048  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_VASCULAR_SYSTEM = 3030049  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CEREBRAL_BLOOD_VESSEL = 3030050  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_INTERNAL_ORGAN = 3030051  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_DIGESTIVE_SYSTEM = 3030052  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_DIGESTIVE_TRACT = 3030053  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_ORAL_CAVITY = 3030054  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_ESOPHAGUS = 3030055  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_STOMACH = 3030056  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_INTESTINE = 3030057  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SMALL_INTESTINE = 3030058  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_DUODENUM = 3030059  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_LARGE_INTESTINE = 3030060  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SALIVARY_GLAND = 3030061  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SUBMANDIBULAR_GLAND = 3030062  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_PANCREAS = 3030063  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_OOTH = 3030064  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_UMS = 3030065  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_PERIODONTAL_TISSUE = 3030066  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_LIVER = 3030067  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_GALLBLADDER = 3030068  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_URINARY_SYSTEM = 3030069  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_KIDNEY = 3030070  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BLADDER = 3030071  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_REPRODUCTIVE_SYSTEM = 3030072  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_ACCESSORY_REPRODUCTIVE_ORGAN = 3030073  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_MALE_REPRODUCTIVE_ORGAN = 3030074  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_TESTIS = 3030075  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_EPIDIDYMIS = 3030076  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_TESTICULAR_APPENDAGE = 3030077  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_PROSTATE = 3030078  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_FEMALE_REPRODUCTIVE_ORGAN = 3030079  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_OVARY = 3030080  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_UTERUS = 3030081  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_ENDOCRINE_SYSTEM = 3030082  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_PITUITARY_GLAND = 3030083  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_THYROID_GLAND = 3030084  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_PARATHYROID_GLAND = 3030085  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_ADRENAL_GLAND = 3030086  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SKIN = 3030087  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SKIN_APPENDAGE = 3030088  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BODY_HAIR = 3030089  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_MUSCLE_SYSTEM = 3030090  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_CRURAL_MUSCLE = 3030091  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SKELETAL_MUSCLE = 3030092  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SKELETAL_SYSTEM = 3030093  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_OSSIFICATION_DELAY = 3030094  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_BONE = 3030095  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_JOINT = 3030096  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_SYSTEMIC_TOXICITY = 3030097  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_WHOLE_BODY = 3030098  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_INHALATION = 3030099  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_WHOLE_BODY_INHALATION = 3030100  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_SINGLE_EXPOSURE_RESPIRATORY_TRACT_INHALATION = 3030101  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_RESPIRATORY_TRACT_IRRITATION = 3031000  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_ANESTHETIC_PROPERTIES = 3031001  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_ANESTHETIC_EFFECTS = 3031002  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_ANESTHETIC_EFFECT = 3031003  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_MAY_CAUSE_DROWSINESS_OR_DIZZINESS = 3031004  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_RESPIRATORY_SYSTEM = 3031005  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_RESPIRATORY_TRACT = 3031006  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BRONCHIAL = 3031007  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_AIRWAY = 3031008  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_UPPER_AIRWAY = 3031009  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_NASAL_CAVITY = 3031010  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_NASAL_MUCOSA = 3031011  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_NASOPHARYNX = 3031012  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_NASAL_TISSUE = 3031013  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_LOWER_AIRWAY = 3031014  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_LARYNX = 3031015  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_TRACHEA = 3031016  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_LUNG = 3031017  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_PNEUMOCONIOSIS = 3031018  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BRAIN = 3031019  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SPINAL_CORD = 3031020  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_NERVOUS = 3031021  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_NERVOUS_SYSTEM = 3031022  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CENTRAL_NERVOUS_SYSTEM = 3031023  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CRANIAL_NERVOUS_SYSTEM = 3031024  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_OPTIC_NERVOUS_SYSTEM = 3031025  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_PERIPHERAL_NERVOUS_SYSTEM = 3031026  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_AUTONOMIC_NERVOUS_SYSTEM = 3031027  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_MOTOR_NERVE = 3031028  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SENSORY_ORGAN = 3031029  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_VISUAL_SYSTEM = 3031030  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_EYE = 3031031  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_AMPHIBLESTRODE = 3031032  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_EARING = 3031033  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_AUDITORY_SYSTEM = 3031034  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BLOOD_SYSTEM = 3031035  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BLOOD_COAGULATION_SYSTEM = 3031036  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_HEMATOPOIETIC_SYSTEM = 3031037  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BLOOD = 3031038  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BONE_MARROW = 3031039  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_LYMPHATIC_SYSTEM = 3031040  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_LYMPH_NODE = 3031041  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_MESENTERIC_LYMPH_NODES = 3031042  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_THYMUS = 3031043  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SPLEEN = 3031044  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_IMMUNE_SYSTEM = 3031045  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CIRCULATORY_SYSTEM = 3031046  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_HEART = 3031047  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CARDIOVASCULAR_SYSTEM = 3031048  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_VASCULAR_SYSTEM = 3031049  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CEREBRAL_BLOOD_VESSEL = 3031050  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_INTERNAL_ORGAN = 3031051  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_DIGESTIVE_SYSTEM = 3031052  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_DIGESTIVE_TRACT = 3031053  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_ORAL_CAVITY = 3031054  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_ESOPHAGUS = 3031055  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_STOMACH = 3031056  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_INTESTINE = 3031057  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SMALL_INTESTINE = 3031058  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_DUODENUM = 3031059  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_LARGE_INTESTINE = 3031060  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SALIVARY_GLAND = 3031061  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SUBMANDIBULAR_GLAND = 3031062  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_PANCREAS = 3031063  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_OOTH = 3031064  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_UMS = 3031065  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_PERIODONTAL_TISSUE = 3031066  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_LIVER = 3031067  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_GALLBLADDER = 3031068  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_URINARY_SYSTEM = 3031069  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_KIDNEY = 3031070  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BLADDER = 3031071  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_REPRODUCTIVE_SYSTEM = 3031072  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_ACCESSORY_REPRODUCTIVE_ORGAN = 3031073  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_MALE_REPRODUCTIVE_ORGAN = 3031074  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_TESTIS = 3031075  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_EPIDIDYMIS = 3031076  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_TESTICULAR_APPENDAGE = 3031077  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_PROSTATE = 3031078  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_FEMALE_REPRODUCTIVE_ORGAN = 3031079  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_OVARY = 3031080  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_UTERUS = 3031081  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_ENDOCRINE_SYSTEM = 3031082  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_PITUITARY_GLAND = 3031083  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_THYROID_GLAND = 3031084  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_PARATHYROID_GLAND = 3031085  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_ADRENAL_GLAND = 3031086  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SKIN = 3031087  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SKIN_APPENDAGE = 3031088  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BODY_HAIR = 3031089  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_MUSCLE_SYSTEM = 3031090  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_CRURAL_MUSCLE = 3031091  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SKELETAL_MUSCLE = 3031092  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SKELETAL_SYSTEM = 3031093  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_OSSIFICATION_DELAY = 3031094  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_BONE = 3031095  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_JOINT = 3031096  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_SYSTEMIC_TOXICITY = 3031097  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_WHOLE_BODY = 3031098  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_INHALATION = 3031099  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_WHOLE_BODY_INHALATION = 3031100  # noqa E501
    SPECIFIC_TARGET_ORGAN_TOXICITY_REPEATED_EXPOSURE_RESPIRATORY_TRACT_INHALATION = 3031101  # noqa E501


class TemparatureUnitId(IntEnum):
    CELSIUS = 100
    FAHRENHEIT = 101
    KELVIN = 102


class BlockType(IntEnum):
    # A greater number means a more tighter constraint
    FORCE_LOGOUT = 10


class UsedTokenType(IntEnum):
    ACCESS_TOKEN = 0
    PASSWORD_RESET = 1
    ACTIVATION = 2
    TFA_TOKEN = 3

class SignalWordId(str, Enum):
    NONE = "NONE"
    WARNING = "WARNING"
    DANGER = "DANGER"

class CountryCode(Enum):
    JP = 'JP'
    US = 'US'

class RelatedLinkType(str, Enum):
    KNOWLEDGE_CENTER = "knowledge_center"
    RELATED = "related"

class TemplateType(str, Enum):
    FREE_DEFAULT = "free_default"  # 無料・デフォルト
    FREE = "free"  # 無料・非デフォルト
    PAID = "paid"  # 有料


class TemplateStatus(str, Enum):
    DRAFT = "draft"  # 下書き
    PUBLISHED = "published"  # 公開
    UNPUBLISHED = "unpublished"  # 非公開
