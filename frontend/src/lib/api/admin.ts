import * as qs from 'qs';

import { apiUrl } from '@/env';
import { GetAdminAssistantLogsWithSds } from '@/interfaces/api/admin/assistantLog';
import { AdminSdsAssortLogResponse } from '@/interfaces/api/admin/assistantLogAssort';
import { AdminGetAssistantLogCrossChecksWithSdsResponse } from '@/interfaces/api/admin/assistantLogCrossCheck';
import {
  SdsAdminShowResponse,
  AdminCreateCompanyRequestBody,
  AdminCreateCompanyResponse,
  AdminGetCompaniesResponseUnit,
  UpdateAdminSdsRequestBody,
} from '@/interfaces/api/admin/company';
import { CompanySdsSingleResponse } from '@/interfaces/api/general/company';
import {
  AdminUpdateSdsRequestBody,
  AdminUpdateSdsResponse,
  IndexAdminSds,
  UpdateAdminSdsAssistantLogResponse,
  UpdateAdminSdsSection8RequestBody,
  DeleteSdsesRequestBody,
} from '@/interfaces/api/admin/sds';
import {
  AdminCreateUserRequestBody,
  AdminCreateUserResponse,
  AdminGetUsers,
  AdminUpdateUserRequestBody,
  AdminUpdateUserResponse,
} from '@/interfaces/api/admin/user';
import axios from 'axios';

function authHeaders(token: string) {
  return {
    headers: {
      Authorization: `Bearer ${token}`,
    },
  };
}

export const adminApi = {
  async adminLogInGetToken(username: string, password: string) {
    const params = new URLSearchParams();
    params.append('username', username);
    params.append('password', password);

    return axios.post(`${apiUrl}/api/v1/admin/login/access-token`, params);
  },
  async adminGetCompanies(token: string) {
    return axios.get<Array<AdminGetCompaniesResponseUnit>>(
      `${apiUrl}/api/v1/admin/companies/`,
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

  async getAdminSds(token: string, sdsUuid: string) {
    return axios.get<SdsAdminShowResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsUuid}`,
      authHeaders(token)
    );
  },

  async getAdminSdsPdf(token: string, companyId: string, sdsUuid: string) {
    return axios.get<CompanySdsSingleResponse>(
      `${apiUrl}/api/v1/admin/companies/${companyId}/sdses/${sdsUuid}`,
      authHeaders(token)
    );
  },

  async getAdminGetSdsAssortLogs(token: string, sdsUuid: string) {
    return axios.get<Array<AdminSdsAssortLogResponse>>(
      `${apiUrl}/api/v1/admin/assistant/log/assorts/${sdsUuid}`,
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

  async updateAdminSdsByExcel(
    token: string,
    sdsId: string,
    form: UpdateAdminSdsRequestBody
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

  async updateAdminSdsStatusId(token: string, sdsId: string, statusId: number) {
    const payload = { status_id: statusId };

    return axios.put(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/status_id`,
      payload,
      authHeaders(token)
    );
  },

  async updateAdminSdsType(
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

    return axios.put<UpdateAdminSdsAssistantLogResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/assistant/log/start`,
      formData,
      authHeaders(token)
    );
  },

  async updateAdminSdsWorkingEnd(token: string, assistantLogId: number) {
    const formData = new FormData();

    return axios.put<UpdateAdminSdsAssistantLogResponse>(
      `${apiUrl}/api/v1/admin/assistant/logs/${assistantLogId}/end`,
      formData,
      authHeaders(token)
    );
  },

  async updateAdminSdsCrossCheckingStart(token: string, sdsId: string) {
    const formData = new FormData();

    return axios.put<UpdateAdminSdsAssistantLogResponse>(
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
  async deleteSdses(token: string, formData: DeleteSdsesRequestBody) {
    const form = new FormData();
    for (const uuid of formData.sds_uuid_list) {
      form.append('sds_uuid_list', uuid);
    }

    return axios.post(
      `${apiUrl}/api/v1/admin/sdses/delete`,
      form,
      authHeaders(token)
    );
  },
};
