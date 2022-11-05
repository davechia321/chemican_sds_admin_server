import { parsePhoneNumberFromString } from 'libphonenumber-js';

const pattern = /\w{8,}/g;
export const required = (value: any): boolean | string => !!value || '必須';
export const fileSize = (file) =>
  !file ||
  !(file.size > 5 * 1024 * 1024) ||
  'File size should be less than 5 MB!';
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
  return (phoneNumber && phoneNumber.isValid()) || `電話番号を入力してください`;
};
