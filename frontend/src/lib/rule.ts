import { parsePhoneNumberFromString } from 'libphonenumber-js';

import { MAX_FILE_SIZE } from '@/lib/constant';

const pattern = /\w{8,}/g;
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
  !!value.match(pattern) || '8文字以上の大文字小文字英数字で入力してください';
export const isComfirmed = (
  input: any,
  inputComfirmation: any,
  text: string
): boolean | string => input == inputComfirmation || text;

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

const patternNumberAndHyphen = /^[0-9\-]+$/g;
const patternNumberAndAlphabetsAndHyphen = /^[0-9a-zA-Z\-]+$/g;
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
