import * as qs from 'qs';

import { apiUrl } from '@/env';
import {
  CompanyFileAdminIndexResponseUnit,
  CompanyFileAdminShowResponse,
  CompanyFileCountResponse,
  CompanyFileDataResponse,
  CompanyFileIndexResponse,
  CompanyFileSingleResponse,
  CompanyShowResponse,
  CompanyUpdateRequestBody,
  CompanyUpdateRequestParams,
  CompanyUserCreateRequestBody,
  CompanyUserCreateResponse,
  CreateBillingPortalSessionRequestBody,
  CreateCompanyFileRequestBody,
  DeleteCompanyFilesRequestBody,
  UpdateAdminCompanyFileRequestBody,
  UpdateCompanyFileRequestBody,
} from '@/interfaces/api/company';
import { DemoRequestBody, DemoResponseBody } from '@/interfaces/api/file';
import {
  InquiryRequestBody,
  QuotationRequestBody,
} from '@/interfaces/api/info';
import { SignUpRequestBody } from '@/interfaces/api/signIn';
import {
  UserCreateRequestBody,
  UserCreateResponse,
  UserIndexResponseUnit,
  UserShowResponse,
  UserUpdateRequestBody,
  UserUpdateResponse,
} from '@/interfaces/api/user';
import axios from 'axios';
import {
  CompanySubscriptionScheduleCreateRequestBody,
  CompanySubscriptionScheduleUpdateRequestBody,
} from './interfaces/api/company';

function authHeaders(token: string) {
  return {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  };
}

export const api = {
  async inquiry(data: InquiryRequestBody) {
    return axios.post(`${apiUrl}/api/v1/info/inquiry`, data);
  },
  async quotation(data: QuotationRequestBody) {
    return axios.post(`${apiUrl}/api/v1/info/quotation`, data);
  },
  async signUp(data: SignUpRequestBody) {
    return axios.post(`${apiUrl}/api/v1/signup/`, data);
  },
  async logInGetToken(username: string, password: string) {
    const params = new URLSearchParams();
    params.append('username', username);
    params.append('password', password);

    return axios.post(`${apiUrl}/api/v1/login/access-token`, params);
  },
  async adminLogInGetToken(username: string, password: string) {
    const params = new URLSearchParams();
    params.append('username', username);
    params.append('password', password);

    return axios.post(`${apiUrl}/api/v1/admin/login/access-token`, params);
  },
  async getCompany(token: string, companyId: string) {
    return axios.get<CompanyShowResponse>(
      `${apiUrl}/api/v1/companies/${companyId}`,
      authHeaders(token)
    );
  },
  async updateCompany(
    token: string,
    params: CompanyUpdateRequestParams,
    payload: CompanyUpdateRequestBody
  ) {
    return axios.put(
      `${apiUrl}/api/v1/companies/${params.companyId}`,
      payload,
      authHeaders(token)
    );
  },
  async deleteCompany(token: string, companyId: string) {
    return axios.delete(
      `${apiUrl}/api/v1/companies/${companyId}`,
      authHeaders(token)
    );
  },
  async getMe(token: string) {
    return axios.get<UserShowResponse>(
      `${apiUrl}/api/v1/users/me`,
      authHeaders(token)
    );
  },
  async updateMe(token: string, data: UserUpdateRequestBody) {
    return axios.put<UserUpdateResponse>(
      `${apiUrl}/api/v1/users/me`,
      data,
      authHeaders(token)
    );
  },
  async getUsers(token: string) {
    return axios.get<UserIndexResponseUnit[]>(
      `${apiUrl}/api/v1/users/`,
      authHeaders(token)
    );
  },
  async updateUser(
    token: string,
    userUuid: string,
    data: UserUpdateRequestBody
  ) {
    return axios.put<UserUpdateResponse>(
      `${apiUrl}/api/v1/users/${userUuid}`,
      data,
      authHeaders(token)
    );
  },
  async createUser(token: string, data: UserCreateRequestBody) {
    return axios.post<UserCreateResponse>(
      `${apiUrl}/api/v1/users/`,
      data,
      authHeaders(token)
    );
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
    return axios.get(
      `${apiUrl}/api/v1/stripe/customer/${customerId}/payment/method`,
      authHeaders(token)
    );
  },
  async getSubscription(token: string, companyId: string) {
    return axios.get(
      `${apiUrl}/api/v1/companies/${companyId}/subscription`,
      authHeaders(token)
    );
  },
  async createSubscriptionSchedule(
    token: string,
    data: CompanySubscriptionScheduleCreateRequestBody,
    companyId: string
  ) {
    return axios.post(
      `${apiUrl}/api/v1/companies/${companyId}/subscription/schedule`,
      data,
      authHeaders(token)
    );
  },
  async updateSubscriptionSchedule(
    token: string,
    data: CompanySubscriptionScheduleUpdateRequestBody,
    companyId: string
  ) {
    return axios.put(
      `${apiUrl}/api/v1/companies/${companyId}/subscription/schedule`,
      data,
      authHeaders(token)
    );
  },

  async getCompanyUser(token: string, companyId: string) {
    return axios.get(
      `${apiUrl}/api/v1/companies/${companyId}/users`,
      authHeaders(token)
    );
  },

  async createCompanyUser(
    token: string,
    companyId: string,
    data: CompanyUserCreateRequestBody
  ) {
    return axios.post<CompanyUserCreateResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/users`,
      data,
      authHeaders(token)
    );
  },

  async deleteCompanyUser(token: string, companyId: string, email: string) {
    return axios.delete(
      `${apiUrl}/api/v1/companies/${companyId}/users/${email}`,
      authHeaders(token)
    );
  },

  async createBillingPortalSession(
    token: string,
    companyId: string,
    data: CreateBillingPortalSessionRequestBody
  ) {
    return axios.post<CompanyUserCreateResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/portal`,
      data,
      authHeaders(token)
    );
  },

  async postDemo(data: DemoRequestBody) {
    const form = new FormData();
    form.append('file', data.file);
    return axios.post<DemoResponseBody>(`${apiUrl}/api/v1/files/demo`, form);
  },

  async getCompanyFiles(
    token: string,
    companyId: string,
    statusIdList?: Array<number>
  ) {
    const query = qs.stringify(
      { status_id_list: statusIdList },
      { indices: false }
    );

    return axios.get<CompanyFileAdminShowResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/files?${query}`,
      authHeaders(token)
    );
  },

  async getAdminCompanyFiles(token: string, statusIdList?: Array<number>) {
    const query = qs.stringify(
      { status_id_list: statusIdList },
      { indices: false }
    );

    return axios.get<Array<CompanyFileAdminIndexResponseUnit>>(
      `${apiUrl}/api/v1/admin/files?${query}`,
      authHeaders(token)
    );
  },

  async getCompanyFilesCount(
    token: string,
    companyId: string,
    statusIdList?: Array<number>
  ) {
    const query = qs.stringify(
      { status_id_list: statusIdList },
      { indices: false }
    );

    return axios.get<CompanyFileCountResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/files/count?${query}`,
      authHeaders(token)
    );
  },

  async getCompanyFileData(token: string, companyId: string, fileUuid: string) {
    return axios.get<CompanyFileDataResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/file/${fileUuid}`,
      authHeaders(token)
    );
  },

  async getAdminCompanyFile(token: string, fileUuid: string) {
    return axios.get<CompanyFileAdminShowResponse>(
      `${apiUrl}/api/v1/admin/files/${fileUuid}`,
      authHeaders(token)
    );
  },

  async getAdminCompanyFileData(
    token: string,
    companyId: string,
    fileUuid: string
  ) {
    return axios.get<CompanyFileSingleResponse>(
      `${apiUrl}/api/v1/admin/companies/${companyId}/files/${fileUuid}`,
      authHeaders(token)
    );
  },

  async createFiles(
    token: string,
    companyId: string,
    formData: CreateCompanyFileRequestBody
  ) {
    const form = new FormData();
    for (const file of formData.files) {
      form.append('sds_list', file);
    }
    form.append('note', formData.note);
    return axios.post(
      `${apiUrl}/api/v1/companies/${companyId}/analisys`,
      form,
      authHeaders(token)
    );
  },

  async deleteCompanyFiles(
    token: string,
    companyId: string,
    formData: DeleteCompanyFilesRequestBody
  ) {
    const form = new FormData();
    for (const uuid of formData.file_uuid_list) {
      form.append('file_uuid_list', uuid);
    }

    return axios.put(
      `${apiUrl}/api/v1/companies/${companyId}/files/delete`,
      form,
      authHeaders(token)
    );
  },

  async updateCompanyFile(
    token: string,
    companyId: string,
    fileId: string,
    formData: UpdateCompanyFileRequestBody
  ) {
    return axios.put(
      `${apiUrl}/api/v1/companies/${companyId}/files/${fileId}`,
      formData,
      authHeaders(token)
    );
  },

  async updateAdminCompanyFile(
    token: string,
    fileId: string,
    form: UpdateAdminCompanyFileRequestBody
  ) {
    const formData = new FormData();
    formData.append('file', form.file);
    formData.append('status_id', String(form.status_id));
    formData.append('assistant_log_id', String(form.assistant_log_id));

    return axios.put(
      `${apiUrl}/api/v1/admin/files/${fileId}/excel`,
      formData,
      authHeaders(token)
    );
  },
};
