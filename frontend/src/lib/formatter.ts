import { parsePhoneNumberFromString, CountryCode } from 'libphonenumber-js';
import { DateTime } from 'luxon';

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

export const formatToDate = (dateTime: string): string => {
  return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日');
};
