import axios from 'axios';
import { apiUrl } from '@/env';
import {
  ISignUp,
  ICompany,
  IUserProfile,
  IUserProfileUpdate,
  IUserProfileCreate,
  ISessionCreate,
  ISubscriptionSchedule,
  ISubscriptionScheduleUpdateRequestBody,
} from './interfaces';

function authHeaders(token: string) {
  return {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  };
}

export const api = {
  async signUp(data: ISignUp) {
    return axios.post(`${apiUrl}/api/v1/signup/`, data);
  },
  async logInGetToken(username: string, password: string) {
    const params = new URLSearchParams();
    params.append('username', username);
    params.append('password', password);

    return axios.post(`${apiUrl}/api/v1/login/access-token`, params);
  },
  async getCompany(token: string, companyId: string) {
    return axios.get<ICompany>(`${apiUrl}/api/v1/companies/${companyId}`, authHeaders(token));
  },
  async deleteCompany(token: string, companyId: string) {
    return axios.delete(`${apiUrl}/api/v1/companies/${companyId}`, authHeaders(token));
  },
  async getMe(token: string) {
    return axios.get<IUserProfile>(`${apiUrl}/api/v1/users/me`, authHeaders(token));
  },
  async updateMe(token: string, data: IUserProfileUpdate) {
    return axios.put<IUserProfile>(`${apiUrl}/api/v1/users/me`, data, authHeaders(token));
  },
  async getUsers(token: string) {
    return axios.get<IUserProfile[]>(`${apiUrl}/api/v1/users/`, authHeaders(token));
  },
  async updateUser(token: string, userId: number, data: IUserProfileUpdate) {
    return axios.put(`${apiUrl}/api/v1/users/${userId}`, data, authHeaders(token));
  },
  async createUser(token: string, data: IUserProfileCreate) {
    return axios.post(`${apiUrl}/api/v1/users/`, data, authHeaders(token));
  },
  async passwordRecovery(email: string) {
    return axios.post(`${apiUrl}/api/v1/password-recovery/${email}`);
  },
  async resetPassword(password: string, token: string) {
    return axios.post(`${apiUrl}/api/v1/reset-password/`, {
      new_password: password,
      token,
    });
  },
  async getPaymentMethods(token: string, customerId: string) {
    return axios.get(`${apiUrl}/api/v1/stripe/customer/${customerId}/payment/method`, authHeaders(token));
  },
  async getSubscription(token: string, companyId: string) {
    return axios.get(
      `${apiUrl}/api/v1/companies/${companyId}/subscription`,
      authHeaders(token)
    );
  },
  async createSubscriptionSchedule(token: string, data: ISubscriptionSchedule, companyId: string) {
    return axios.post(
      `${apiUrl}/api/v1/companies/${companyId}/subscription/schedule`,
      data,
      authHeaders(token)
    );
  },
  async updateSubscriptionSchedule(
    token: string,
    data: ISubscriptionScheduleUpdateRequestBody,
    companyId: string,
  ) {
    return axios.put(
      `${apiUrl}/api/v1/companies/${companyId}/subscription/schedule`,
      data,
      authHeaders(token)
    );
  },
};
