import * as qs from 'qs';

import { apiUrl } from '@/env';
import { SdsAdminShowResponse } from '@/interfaces/api/admin/company';
import {
  CompanySdsCountResponse,
  CompanySdsDataResponse,
  CompanySdsShowResponse,
  CompanyShowResponse,
  CompanySubscriptionScheduleCreateRequestBody,
  CompanySubscriptionScheduleUpdateRequestBody,
  CompanyUpdateRequestBody,
  CompanyUpdateRequestParams,
  CompanyUserCreateRequestBody,
  CompanyUserCreateResponse,
  CompanyWhitelistIpCreateRequestBody,
  CompanyWhitelistIpCreateResponse,
  CreateBillingPortalSessionRequestBody,
  CreateCompanySdsRequestUnit,
  DeleteCompanySdsesRequestBody,
  UpdateCompanySdsRequestBody,
  CompanySdsIndexResponse,
} from '@/interfaces/api/general/company';
import { GetDynamicLists } from '@/interfaces/api/general/dynamicList';
import {
  InquiryRequestBody,
  QuotationRequestBody,
} from '@/interfaces/api/general/info';
import {
  DemoRequestBody,
  DemoResponseBody,
} from '@/interfaces/api/general/sds';
import { SignUpRequestBody } from '@/interfaces/api/general/signIn';
import {
  UserShowResponse,
  UserUpdateRequestBody,
  UserUpdateResponse,
} from '@/interfaces/api/general/user';
import axios from 'axios';

function authHeaders(token: string) {
  return {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  };
}

export const generalApi = {
  async inquiry(data: InquiryRequestBody) {
    return axios.post(`${apiUrl}/api/v1/info/inquiry`, data);
  },
  async quotation(data: QuotationRequestBody) {
    return axios.post(`${apiUrl}/api/v1/info/quotation`, data);
  },
  async signUp(data: SignUpRequestBody) {
    return axios.post(`${apiUrl}/api/v1/signup`, data);
  },
  async logInGetToken(username: string, password: string) {
    const params = new URLSearchParams();
    params.append('username', username);
    params.append('password', password);

    return axios.post(`${apiUrl}/api/v1/login/access-token`, params);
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
  async passwordRecovery(email: string) {
    return axios.post(`${apiUrl}/api/v1/password-recovery/${email}`);
  },
  async resetPassword(password: string, token: string) {
    return axios.post(`${apiUrl}/api/v1/reset-password/`, {
      new_password: password,
      token,
    });
  },
  async regenerateActivationMail(data: { email: string }) {
    return axios.post(`${apiUrl}/api/v1/activation/regeneration`, data);
  },
  async activateUser(data: { token: string }) {
    return axios.put(`${apiUrl}/api/v1/signup/activation`, data);
  },
  async getPaymentMethods(token: string, companyId: string) {
    return axios.get(
      `${apiUrl}/api/v1/companies/${companyId}/payment/methods`,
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
    return axios.post<DemoResponseBody>(`${apiUrl}/api/v1/sdses/demo`, form);
  },

  async getCompanySds(token: string, companyId: string, sdsId: string) {
    return axios.get<CompanySdsShowResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/sdses/${sdsId}`,
      authHeaders(token)
    );
  },

  async getCompanySdses(
    token: string,
    companyId: string,
    page: number,
    limit: number,
    keywordList: Array<string>,
    statusIdList?: Array<number>
  ) {
    const query = qs.stringify(
      {
        page: page,
        limit: limit,
        status_id_list: statusIdList,
        keywordList: keywordList,
      },
      { indices: false }
    );

    return axios.get<CompanySdsIndexResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/sdses?${query}`,
      authHeaders(token)
    );
  },

  async getCompanySdsesCount(
    token: string,
    companyId: string,
    keywordList: Array<string>,
    statusIdList?: Array<number>
  ) {
    const query = qs.stringify(
      { status_id_list: statusIdList, keywordList: keywordList },
      { indices: false }
    );

    return axios.get<CompanySdsCountResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/sdses/count?${query}`,
      authHeaders(token)
    );
  },
  async getCompanySdsPdf(token: string, companyId: string, sdsUuid: string) {
    return axios.get<CompanySdsDataResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/sds/${sdsUuid}/pdf`,
      authHeaders(token)
    );
  },

  async getCompanySdsesExport(
    token: string,
    companyId: string,
    statusIdList: Array<number>
  ) {
    const query = qs.stringify(
      { status_id_list: statusIdList },
      { indices: false }
    );

    return axios.get(
      `${apiUrl}/api/v1/companies/${companyId}/sdses/export?${query}`,
      authHeaders(token)
    );
  },

  async getGcsSignedUrl(
    token: string,
    companyId: string,
    sdsList: Array<CreateCompanySdsRequestUnit>
  ) {
    return axios.post<Array<CreateCompanySdsRequestUnit>>(
      `${apiUrl}/api/v1/companies/${companyId}/get_signed_url`,
      sdsList,
      authHeaders(token)
    );
  },

  async createSdses(
    token: string,
    companyId: string,
    sdsList: Array<CreateCompanySdsRequestUnit>
  ) {
    return axios.post(
      `${apiUrl}/api/v1/companies/${companyId}/sdses`,
      sdsList,
      authHeaders(token)
    );
  },

  async deleteCompanySdses(
    token: string,
    companyId: string,
    formData: DeleteCompanySdsesRequestBody
  ) {
    const form = new FormData();
    for (const uuid of formData.sds_uuid_list) {
      form.append('sds_uuid_list', uuid);
    }

    return axios.put(
      `${apiUrl}/api/v1/companies/${companyId}/sdses/delete`,
      form,
      authHeaders(token)
    );
  },

  async updateCompanySds(
    token: string,
    companyId: string,
    sdsId: string,
    formData: UpdateCompanySdsRequestBody
  ) {
    return axios.put(
      `${apiUrl}/api/v1/companies/${companyId}/sdses/${sdsId}`,
      formData,
      authHeaders(token)
    );
  },

  async getCompanyWhitelistIp(token: string, companyId: string) {
    return axios.get(
      `${apiUrl}/api/v1/companies/${companyId}/whitelist_ips`,
      authHeaders(token)
    );
  },

  async createCompanyWhitelistIp(
    token: string,
    companyId: string,
    data: CompanyWhitelistIpCreateRequestBody
  ) {
    return axios.post<CompanyWhitelistIpCreateResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/whitelist_ips`,
      data,
      authHeaders(token)
    );
  },

  async deleteCompanyWhitelistIp(
    token: string,
    companyId: string,
    ip_address: string
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/companies/${companyId}/whitelist_ips/${ip_address}`,
      authHeaders(token)
    );
  },

  async getClientIp(token: string) {
    return axios.get(
      `${apiUrl}/api/v1/utils/get-client-ip`,
      authHeaders(token)
    );
  },
  async getDynamicList(token: string, dynamicListId: number) {
    return axios.get<GetDynamicLists>(
      `${apiUrl}/api/v1/dynamic_lists/${dynamicListId}`,
      authHeaders(token)
    );
  },
  async getDynamicLists(token: string, page: number, limit: number) {
    const queryParams: any = { page: page, limit: limit };

    const query = qs.stringify(queryParams, { indices: false });

    return axios.get<GetDynamicLists>(
      `${apiUrl}/api/v1/dynamic_lists?${query}`,
      authHeaders(token)
    );
  },
  async getDynamicListResults(token: string, dynamicListId: number) {
    return axios.get(
      `${apiUrl}/api/v1/dynamic_list_results/${dynamicListId}`,
      authHeaders(token)
    );
  },
  async getExportDynamicListResults(token: string, dynamicListId: number) {
    return axios.get(
      `${apiUrl}/api/v1/dynamic_list_results/${dynamicListId}/export`,
      {
        ...authHeaders(token),
        responseType: 'blob',
      }
    );
  },
  async requestDynamicList(
    token: string,
    data: { company_name: string; description: string }
  ) {
    return axios.post(
      `${apiUrl}/api/v1/dynamic_lists/request`,
      data,
      authHeaders(token)
    );
  },
};
