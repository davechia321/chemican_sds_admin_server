import { CountryCode, parsePhoneNumberFromString } from 'libphonenumber-js';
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

export const formatToDateTime = (dateTime: string): string => {
  return DateTime.fromISO(dateTime).toFormat('yyyy年MM月dd日 hh時mm分');
};

export const formatByteToMB = (byte: number): number => {
  return Math.ceil((byte / (1024 * 1024)) * 10) / 10;
};
