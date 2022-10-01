const pattern = /\w{8,}/g;
export const required = (value: any): boolean | string => !!value || '必須';
export const isRightLengthPassword = (value: any): boolean | string =>
  !!value.match(pattern) || '8文字以上の大文字小文字英数字で入力してください';
export const isComfirmed = (
  input: any,
  inputComfirmation: any,
  text: string
): boolean | string => input == inputComfirmation || text;
