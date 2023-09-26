import { parsePhoneNumberFromString } from 'libphonenumber-js';

import { FormItem } from '@/interfaces/lib/model';
import { MAX_FILE_SIZE } from '@/lib/constant';
import {
  companyNamePattern,
  departmentNamePattern,
  ipV4Regex,
  ipV6Regex,
  nullCharacterRegex,
  patternNumberAndAlphabetsAndHyphen,
  patternNumberAndHyphen,
  patternPassword,
  patternPasswordForLogin,
  positionNamePattern,
  sqlSelectRegex,
} from '@/lib/regex';

export const required = (value: any): boolean | string => {
  return !!value || '必須';
};
export const requiredSelection = (value: Array<any>): boolean | string =>
  value.length > 0 || '必須';
export const selectBool = (value: any): boolean | string =>
  value !== undefined || '必須';
export const fileSize = (file) =>
  !file ||
  !(file.size > MAX_FILE_SIZE) ||
  'File size should be less than 10 MB!';
export const isRightLengthPassword = (value: any): boolean | string =>
  !!value.match(patternPassword) ||
  `8文字以上かつ半角英大文字・半角英小文字・半角数字・記号(!"#$%&'()*+,-./:;<=>?@[\\]^_\`{|}~)をそれぞれ最低1回以上使用してください`;
export const isRightLengthPasswordForLogin = (value: any): boolean | string =>
  !!value.match(patternPasswordForLogin) ||
  `8文字以上の大小半角英数字記号(!"#$%&'()*+,-./:;<=>?@[\\]^_\`{|}~)で入力してください`;
export const isComfirmed = (
  input: any,
  inputComfirmation: any,
  text: string
): boolean | string => input == inputComfirmation || text;
export const sqlSelect = (value: any): boolean | string =>
  !!sqlSelectRegex.test(value) || 'SELECT文以外は使用できません';
// eslint-disable-next-line
export const phoneNumber = (value: any): boolean | string => {
  // 空文字の場合は許可
  if (!value) {
    return false;
  }
  const phoneNumber = parsePhoneNumberFromString(value, 'JP');
  return (
    (phoneNumber && phoneNumber.isValid()) ||
    `半角数字（半角ハイフンなし）で入力してください。半角数字＋半角ハイフンへ自動変換されます。`
  );
};

export const isCompanyName = (value: any): boolean | string =>
  !!value.match(companyNamePattern) ||
  '企業名が無効です。企業名には日本語、アルファベット、数字等を使用してください（特殊文字等は文頭で使用できません）。';

export const isDepartmentName = (value: any): boolean | string =>
  !!value.match(departmentNamePattern) ||
  '部署名が無効です。部署名には日本語、アルファベット、数字等を使用してください（特殊文字等は文頭で使用できません）。';

export const isPositionName = (value: any): boolean | string =>
  !!value.match(positionNamePattern) ||
  '役職・職位が無効です。役職・職位には日本語、アルファベット、数字等を使用してください（特殊文字等は文頭で使用できません）。';

export const isNumberAndHyphen = (value: any): boolean | string =>
  !!value.match(patternNumberAndHyphen) ||
  '半角英数字とハイフンのみ使用可能です';

export const isNumberAndAlphabetsAndHyphen = (value: any): boolean | string =>
  !!value.match(patternNumberAndAlphabetsAndHyphen) ||
  '半角英数字とハイフンのみ使用可能です';
export const isNumberAndHyphenArray = (value: Array<any>): boolean | string => {
  let valid = true;

  for (const v of value) {
    if (!v.match(patternNumberAndHyphen)) {
      valid = false;
      break;
    }
  }

  return valid || '半角数字とハイフンのみ使用可能です';
};
export const isNumberAndAlphabetsAndHyphenArray = (
  value: Array<any>
): boolean | string => {
  let valid = true;

  for (const v of value) {
    if (!v.match(patternNumberAndAlphabetsAndHyphen)) {
      valid = false;
      break;
    }
  }

  return valid || '半角英数字とハイフンのみ使用可能です';
};

export const isIpAddress = (value: any): boolean | string => {
  if (new RegExp(`(?:^${ipV4Regex}$)|(?:^${ipV6Regex}$)`).test(value)) {
    return true;
  } else {
    return 'IPアドレスの形式が正しくありません';
  }
};

export const hasNoNullText = (value: any): boolean | string => {
  if (new RegExp(nullCharacterRegex).test(value)) {
    return '有効でないスペースが含まれています。手入力で再度入力してください。';
  } else {
    return true;
  }
};
export const hasNoNullTextArray = (value: Array<any>): boolean | string => {
  for (const v of value) {
    if (new RegExp(nullCharacterRegex).test(v)) {
      return '有効でないスペースが含まれています。手入力で再度入力してください。';
    }
  }

  return true;
};
export const hasNoNullTextItem = (value: FormItem): boolean | string => {
  if (new RegExp(nullCharacterRegex).test(value.text)) {
    return '有効でないスペースが含まれています。手入力で再度入力してください。';
  }

  return true;
};

export const isFloat = (value: any): boolean | string =>
  !!String(value).match(/^[-]?\d+(\.\d+)?$/) ||
  '半角数字(小数を含む)のみ使用可能です';
export const isFloatOrNull = (value: any): boolean | string => {
  if (value == null) {
    return true;
  }
  return !!String(value).match(/^[-]?\d+(\.\d+)?$/) ||
  !!value == null ||
  '半角数字(小数を含む)のみ使用可能です';
}