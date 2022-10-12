import { parsePhoneNumberFromString, CountryCode } from 'libphonenumber-js';

export const parsePhone = (phone: string, country?: CountryCode): string => {
  const phoneNumber = parsePhoneNumberFromString(phone, country);
  if (phoneNumber) {
    return phoneNumber.format('NATIONAL');
  }
  return '';
};

export const formatPhoneNumber = (
  phone: string,
  country?: CountryCode
): string => {
  const phoneNumber = parsePhoneNumberFromString(phone, country);

  if (phoneNumber) {
    return phoneNumber.number;
  }

  return '';
};
