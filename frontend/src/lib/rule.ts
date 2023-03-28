import { parsePhoneNumberFromString } from 'libphonenumber-js';

import { MAX_FILE_SIZE } from '@/lib/constant';
import {
  patternPassword,
  patternNumberAndHyphen,
  patternNumberAndAlphabetsAndHyphen,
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
  '8文字以上の大文字小文字英数字で入力してください';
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

// IPアドレスのバリデーション
const ipV4Regex =
  '(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]\\d|\\d)(?:\\.(?:25[0-5]|2[0-4]\\d|1\\d\\d|[1-9]\\d|\\d)){3}';

const IpV6OctateRegex = '[a-fA-F\\d]{1,4}';

const ipV6Regex = `
(?:
(?:${IpV6OctateRegex}:){7}(?:${IpV6OctateRegex}|:)|                                   
(?:${IpV6OctateRegex}:){6}(?:${ipV4Regex}|:${IpV6OctateRegex}|:)|                             
(?:${IpV6OctateRegex}:){5}(?::${ipV4Regex}|(?::${IpV6OctateRegex}){1,2}|:)|                   
(?:${IpV6OctateRegex}:){4}(?:(?::${IpV6OctateRegex}){0,1}:${ipV4Regex}|(?::${IpV6OctateRegex}){1,3}|:)| 
(?:${IpV6OctateRegex}:){3}(?:(?::${IpV6OctateRegex}){0,2}:${ipV4Regex}|(?::${IpV6OctateRegex}){1,4}|:)| 
(?:${IpV6OctateRegex}:){2}(?:(?::${IpV6OctateRegex}){0,3}:${ipV4Regex}|(?::${IpV6OctateRegex}){1,5}|:)| 
(?:${IpV6OctateRegex}:){1}(?:(?::${IpV6OctateRegex}){0,4}:${ipV4Regex}|(?::${IpV6OctateRegex}){1,6}|:)| 
(?::(?:(?::${IpV6OctateRegex}){0,5}:${ipV4Regex}|(?::${IpV6OctateRegex}){1,7}|:))            
)(?:%[0-9a-zA-Z]{1,})?|(\:\:\d)                                            
`
  .replace(/\s*\/\/.*$/gm, '')
  .replace(/\n/g, '')
  .trim();

export const isIpAddress = (value: any): boolean | string => {
  if (new RegExp(`(?:^${ipV4Regex}$)|(?:^${ipV6Regex}$)`).test(value)) {
    return true;
  } else {
    return 'IPアドレスの形式が正しくありません';
  }
};
