import * as qs from 'qs';

import { apiUrl } from '@/env';
import { GetAdminAssistantLogsWithSds } from '@/interfaces/api/assistantLog';
import { AdminCompanySdsAssortLogResponse } from '@/interfaces/api/assistantLogAssort';
import { AdminGetAssistantLogCrossChecksWithSdsResponse } from '@/interfaces/api/assistantLogCrossCheck';
import {
  AdminCreateCompanyRequestBody,
  AdminCreateCompanyResponse,
  AdminGetCompaniesResponseUnit,
  CompanySdsAdminShowResponse,
  CompanySdsCountResponse,
  CompanySdsDataResponse,
  CompanySdsShowResponse,
  CompanySdsSingleResponse,
  CompanyShowResponse,
  CompanyUpdateRequestBody,
  CompanyUpdateRequestParams,
  CompanyUserCreateRequestBody,
  CompanyUserCreateResponse,
  CreateBillingPortalSessionRequestBody,
  CreateCompanySdsRequestUnit,
  DeleteCompanySdsesRequestBody,
  UpdateAdminCompanySdsRequestBody,
  UpdateCompanySdsRequestBody,
} from '@/interfaces/api/company';
import {
  InquiryRequestBody,
  QuotationRequestBody,
} from '@/interfaces/api/info';
import {
  AdminUpdateSdsRequestBody,
  AdminUpdateSdsResponse,
  DemoRequestBody,
  DemoResponseBody,
  IndexAdminSds,
  UpdateAdminCompanySdsAssistantLogResponse,
  UpdateAdminSdsSection8RequestBody,
} from '@/interfaces/api/sds';
import { SignUpRequestBody } from '@/interfaces/api/signIn';
import {
  AdminCreateUserRequestBody,
  AdminCreateUserResponse,
  AdminGetUsers,
  AdminUpdateUserRequestBody,
  AdminUpdateUserResponse,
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
  async adminGetCompanies(token: string) {
    return axios.get<Array<AdminGetCompaniesResponseUnit>>(
      `${apiUrl}/api/v1/admin/companies/`,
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
  async adminGetUsers(token: string, page: number, limit: number) {
    const query = qs.stringify(
      { page: page, limit: limit },
      { indices: false }
    );

    return axios.get<AdminGetUsers>(
      `${apiUrl}/api/v1/admin/users?${query}`,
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
  async adminCreateUser(token: string, data: AdminCreateUserRequestBody) {
    return axios.post<AdminCreateUserResponse>(
      `${apiUrl}/api/v1/admin/users`,
      data,
      authHeaders(token)
    );
  },
  async adminUpdateUser(
    token: string,
    userId: string,
    data: AdminUpdateUserRequestBody
  ) {
    return axios.put<AdminUpdateUserResponse>(
      `${apiUrl}/api/v1/admin/users/${userId}`,
      data,
      authHeaders(token)
    );
  },
  async adminDeleteUser(token: string, userId: string) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/users/${userId}`,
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

    return axios.get<CompanySdsAdminShowResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/sdses?${query}`,
      authHeaders(token)
    );
  },

  async getAdminSdses(
    token: string,
    page: number,
    limit: number,
    showDeletedSds: boolean,
    keywordList: Array<string>,
    statusIdList?: Array<number>
  ) {
    const query = qs.stringify(
      {
        page: page,
        limit: limit,
        status_id_list: statusIdList,
        keywordList: keywordList,
        show_deleted_sds: showDeletedSds,
      },
      { indices: false }
    );

    return axios.get<IndexAdminSds>(
      `${apiUrl}/api/v1/admin/sdses?${query}`,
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

  async getAdminAssistantLogsWithSds(
    token: string,
    userId: string,
    page: number,
    limit: number,
    showDeletedSds: boolean,
    statusIdList: Array<number>
  ) {
    const query = qs.stringify(
      {
        status_id_list: statusIdList,
        page: page,
        limit: limit,
        show_deleted_sds: showDeletedSds,
      },
      { indices: false }
    );

    return axios.get<GetAdminAssistantLogsWithSds>(
      `${apiUrl}/api/v1/admin/assistant/logs/${userId}?${query}`,
      authHeaders(token)
    );
  },

  async getCompanySdsData(token: string, companyId: string, sdsUuid: string) {
    return axios.get<CompanySdsDataResponse>(
      `${apiUrl}/api/v1/companies/${companyId}/sds/${sdsUuid}`,
      authHeaders(token)
    );
  },

  async getCompanySdsesAsExcel(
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

  async getAdminCompanySds(token: string, sdsUuid: string) {
    return axios.get<CompanySdsAdminShowResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsUuid}`,
      authHeaders(token)
    );
  },

  async getAdminCompanySdsData(
    token: string,
    companyId: string,
    sdsUuid: string
  ) {
    return axios.get<CompanySdsSingleResponse>(
      `${apiUrl}/api/v1/admin/companies/${companyId}/sdses/${sdsUuid}`,
      authHeaders(token)
    );
  },

  async getAdminGetCompanySdsAssortLogs(token: string, sdsUuid: string) {
    return axios.get<Array<AdminCompanySdsAssortLogResponse>>(
      `${apiUrl}/api/v1/admin/assistant/log/assorts/${sdsUuid}`,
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
      `${apiUrl}/api/v1/companies/${companyId}/analisys`,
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

  async updateAdminSdsSection8(
    token: string,
    sdsId: string,
    form: UpdateAdminSdsSection8RequestBody
  ) {
    const formData = new FormData();
    formData.append('file', form.file);

    return axios.put(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/excel/section8`,
      formData,
      authHeaders(token)
    );
  },

  async updateAdminCompanySds(
    token: string,
    sdsId: string,
    form: UpdateAdminCompanySdsRequestBody
  ) {
    const formData = new FormData();
    formData.append('file', form.file);
    formData.append('status_id', String(form.status_id));
    formData.append('assistant_log_id', String(form.assistant_log_id));

    return axios.put(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/excel`,
      formData,
      authHeaders(token)
    );
  },

  async updateAdminDeleteAssinstantLogs(token: string, assistantLogid: number) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/assistant/logs/${assistantLogid}`,
      authHeaders(token)
    );
  },

  async adminCreateAssinstantLogsAssort(
    token: string,
    userId: string,
    sdsId: string,
    comment: string
  ) {
    const payload = { user_id: userId, sds_id: sdsId, comment: comment };

    return axios.post(
      `${apiUrl}/api/v1/admin/assistant/log/assorts`,
      payload,
      authHeaders(token)
    );
  },

  async adminCreateAssinstantLogsCannotAnalysis(
    token: string,
    userId: string,
    sdsId: string,
    comment: string
  ) {
    const payload = { user_id: userId, sds_id: sdsId, comment: comment };

    return axios.post(
      `${apiUrl}/api/v1/admin/assistant/log/cannot/analysis`,
      payload,
      authHeaders(token)
    );
  },

  async updateAdminCompanySdsStatusId(
    token: string,
    sdsId: string,
    statusId: number
  ) {
    const payload = { status_id: statusId };

    return axios.put(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/status_id`,
      payload,
      authHeaders(token)
    );
  },

  async updateAdminCompanySdsType(
    token: string,
    id: number,
    sds_id: string,
    language_id: number,
    fee: number,
    is_embedded: boolean
  ) {
    const payload = {
      id: id,
      sds_id: sds_id,
      language_id: language_id,
      fee: fee,
      is_embedded: is_embedded,
    };

    return axios.put(
      `${apiUrl}/api/v1/admin/sds_types/${sds_id}`,
      payload,
      authHeaders(token)
    );
  },

  async updateAdminSdsWorkingStart(token: string, sdsId: string) {
    const formData = new FormData();

    return axios.put<UpdateAdminCompanySdsAssistantLogResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/assistant/log/start`,
      formData,
      authHeaders(token)
    );
  },

  async updateAdminSdsWorkingEnd(token: string, assistantLogId: number) {
    const formData = new FormData();

    return axios.put<UpdateAdminCompanySdsAssistantLogResponse>(
      `${apiUrl}/api/v1/admin/assistant/logs/${assistantLogId}/end`,
      formData,
      authHeaders(token)
    );
  },

  async updateAdminSdsCrossCheckingStart(token: string, sdsId: string) {
    const formData = new FormData();

    return axios.put<UpdateAdminCompanySdsAssistantLogResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/assistant/log/crosscheck/start`,
      formData,
      authHeaders(token)
    );
  },

  async adminGetAssistantLogCrossChecksWithSds(
    token: string,
    userId: string,
    page: number,
    limit: number,
    showDeletedSds: boolean,
    statusIdList: Array<number>
  ) {
    const query = qs.stringify(
      {
        status_id_list: statusIdList,
        page: page,
        limit: limit,
        show_deleted_sds: showDeletedSds,
      },
      { indices: false }
    );

    return axios.get<AdminGetAssistantLogCrossChecksWithSdsResponse>(
      `${apiUrl}/api/v1/admin/assistant/log/cross/checks/${userId}?${query}`,
      authHeaders(token)
    );
  },

  async adminUpdateSds(
    token: string,
    sdsId: string,
    formData: AdminUpdateSdsRequestBody
  ) {
    return axios.put<AdminUpdateSdsResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}`,
      formData,
      authHeaders(token)
    );
  },

  async adminUpdateAssistantLogCrossCheckEnd(
    token: string,
    assistantLogCrossCheckId: number
  ) {
    const formData = new FormData();

    return axios.put(
      `${apiUrl}/api/v1/admin/assistant/log/cross/checks/${assistantLogCrossCheckId}/end`,
      formData,
      authHeaders(token)
    );
  },
  async adminCreateCompany(token: string, data: AdminCreateCompanyRequestBody) {
    return axios.post<AdminCreateCompanyResponse>(
      `${apiUrl}/api/v1/admin/companies`,
      data,
      authHeaders(token)
    );
  },
};
