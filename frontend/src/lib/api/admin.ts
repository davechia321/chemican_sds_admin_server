import * as qs from 'qs';

import { apiUrl } from '@/env';
import { GetAdminAssistantLogsWithSds } from '@/interfaces/api/admin/assistantLog';
import { AdminSdsAssortLogResponse } from '@/interfaces/api/admin/assistantLogAssort';
import { AdminGetAssistantLogCrossChecksWithSdsResponse } from '@/interfaces/api/admin/assistantLogCrossCheck';
import {
  AdminCreateCompanyRequestBody,
  AdminCreateCompanyResponse,
  AdminGetCompaniesResponseUnit,
  SdsAdminShowResponse,
} from '@/interfaces/api/admin/company';
import {
  AdminCreateDynamicListRequestBody,
  AdminCreateDynamicListResponse,
  AdminGetDynamicLists,
  AdminUpdateDynamicListRequestBody,
  AdminUpdateDynamicListResponse,
} from '@/interfaces/api/admin/dynamicList';
import {
  AdminUpdateSdsRequestBody,
  AdminUpdateSdsResponse,
  DeleteSdsesRequestBody,
  IndexAdminSds,
  UpdateAdminSdsAssistantLogResponse,
} from '@/interfaces/api/admin/sds';
import {
  CreateAdminSdsGhsRepeatedExposureResponse,
  CreateAdminSdsGhsReproductiveToxicityResponse,
  CreateAdminSdsGhsSingleExposureResponse,
  CreateAdminSdsProductResponse,
  CreateAdminSdsSection15CasResponse,
  CreateAdminSdsSection15MaterialResponse,
  CreateAdminSdsSection15Response,
  CreateAdminSdsSection1ImporterResponse,
  CreateAdminSdsSection1ManufacturerResponse,
  CreateAdminSdsSection3CasResponse,
  CreateAdminSdsSection3Response,
  CreateAdminSdsSection8ACGIHCasResponse,
  CreateAdminSdsSection8ACGIHMaterialResponse,
  CreateAdminSdsSection8ACGIHResponse,
  CreateAdminSdsSection8DNELDMELCasResponse,
  CreateAdminSdsSection8DNELDMELMaterialResponse,
  CreateAdminSdsSection8DNELDMELResponse,
  CreateAdminSdsSection8JSOHCasResponse,
  CreateAdminSdsSection8JSOHMaterialResponse,
  CreateAdminSdsSection8JSOHResponse,
  CreateAdminSdsSection8Response,
  CreateAdminSdsSection9Response,
} from '@/interfaces/api/admin/sds_section';
import {
  AdminCreateUserRequestBody,
  AdminCreateUserResponse,
  AdminGetUsers,
  AdminUpdateUserRequestBody,
  AdminUpdateUserResponse,
} from '@/interfaces/api/admin/user';
import { CompanySdsSingleResponse } from '@/interfaces/api/general/company';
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
  async adminGetCompanies(token: string, page: number, limit: number) {
    const query = qs.stringify(
      { page: page, limit: limit },
      { indices: false }
    );

    return axios.get<Array<AdminGetCompaniesResponseUnit>>(
      `${apiUrl}/api/v1/admin/companies?${query}`,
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
  async adminGetDynamicLists(
    token: string,
    page: number,
    limit: number,
    companyId: string
  ) {
    const queryParams: any = { page: page, limit: limit };

    if (companyId) {
      queryParams.company_id = companyId;
    }

    const query = qs.stringify(queryParams, { indices: false });

    return axios.get<AdminGetDynamicLists>(
      `${apiUrl}/api/v1/admin/dynamic_lists?${query}`,
      authHeaders(token)
    );
  },
  async adminCreateDynamicList(
    token: string,
    data: AdminCreateDynamicListRequestBody
  ) {
    return axios.post<AdminCreateDynamicListResponse>(
      `${apiUrl}/api/v1/admin/dynamic_lists`,
      data,
      authHeaders(token)
    );
  },
  async adminUpdateDynamicList(
    token: string,
    id: number,
    data: AdminUpdateDynamicListRequestBody
  ) {
    return axios.put<AdminUpdateDynamicListResponse>(
      `${apiUrl}/api/v1/admin/dynamic_lists/${id}`,
      data,
      authHeaders(token)
    );
  },
  async adminDeleteDynamicList(token: string, id: number) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/dynamic_lists/${id}`,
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
  async adminRegenerateActivationMail(data: { email: string }) {
    return axios.post(`${apiUrl}/api/v1/admin/activation/regeneration`, data);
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
      `${apiUrl}/api/v1/admin/companies/${companyId}/sdses/${sdsUuid}/pdf`,
      authHeaders(token)
    );
  },

  async getAdminGetSdsAssortLogs(token: string, sdsUuid: string) {
    return axios.get<Array<AdminSdsAssortLogResponse>>(
      `${apiUrl}/api/v1/admin/assistant/log/assorts/${sdsUuid}`,
      authHeaders(token)
    );
  },

  async getAdminSdsCrossCheckComments(token: string, sdsUuid: string) {
    return axios.get<Array<AdminSdsAssortLogResponse>>(
      `${apiUrl}/api/v1/admin/assistant/log/cross/check/comments/${sdsUuid}`,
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

  async updateAdminSdsTypeAndAssistantLogStart(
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
      `${apiUrl}/api/v1/admin/sds_types/${sds_id}/assistant/log/start`,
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
  async adminUpdateAssistantLogCrossCheckToAssistantDone(
    token: string,
    assistantLogCrossCheckId: number
  ) {
    const formData = new FormData();
    return axios.put(
      `${apiUrl}/api/v1/admin/assistant/log/cross/checks/${assistantLogCrossCheckId}/to_assistant_done`,
      formData,
      authHeaders(token)
    );
  },
  async adminUpdateAssistantLogCrossCheckToAssistantChecking(
    token: string,
    assistantLogCrossCheckId: number,
    userId: string,
    sdsId: string,
    comment: string
  ) {
    const payload = {
      user_id: userId,
      sds_id: sdsId,
      assistant_log_cross_check_id: assistantLogCrossCheckId,
      comment: comment,
    };

    return axios.put(
      `${apiUrl}/api/v1/admin/assistant/log/cross/checks/${assistantLogCrossCheckId}/to_assistant_checking`,
      payload,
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

  async adminCreateAdminSdsProduct(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    form.append('sds_product_id', String(sdsProductId));

    return axios.post<CreateAdminSdsProductResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection1Manufacturer(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection1ManufacturerResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section1/manufacturer`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection1Importer(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection1ImporterResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section1/importer`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection2ReproductiveToxicity(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsGhsReproductiveToxicityResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section2/ghs/reproductive/toxicity`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection2SingleExposure(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsGhsSingleExposureResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section2/ghs/single/exposure`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection2RepeatedExposure(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsGhsRepeatedExposureResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section2/ghs/repeated/exposure`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection3(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection3Response>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section3`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection3Cas(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection3Id: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection3CasResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section3/${sdsSection3Id}/cas`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8(token: string, sdsId: string) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8Response>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/section8`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8ACGIH(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8ACGIHResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/acgih`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8ACGIHMaterial(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8ACGIHId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8ACGIHMaterialResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/acgih/${sdsSection8ACGIHId}/material`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8ACGIHCas(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8ACGIHId: number,
    materialId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8ACGIHCasResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/acgih/${sdsSection8ACGIHId}/material/${materialId}/cas`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8JSOH(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8JSOHResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/jsoh`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8JSOHMaterial(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8JSOHId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8JSOHMaterialResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/jsoh/${sdsSection8JSOHId}/material`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8JSOHCas(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8JSOHId: number,
    materialId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8JSOHCasResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/jsoh/${sdsSection8JSOHId}/material/${materialId}/cas`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8DNELDMEL(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8DNELDMELResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/dnel_dmel`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8DNELDMELMaterial(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8DNELDMELId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8DNELDMELMaterialResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/dnel_dmel/${sdsSection8DNELDMELId}/material`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection8DNELDMELCas(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8DNELDMELId: number,
    materialId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection8DNELDMELCasResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/dnel_dmel/${sdsSection8DNELDMELId}/material/${materialId}/cas`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection9(
    token: string,
    sdsId: string,
    sdsProductId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection9Response>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section9`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection15(
    token: string,
    sdsId: string,
    sdsProductId: number,
    applicable: number
  ) {
    const form = new FormData();
    form.append('applicable', String(applicable));
    return axios.post<CreateAdminSdsSection15Response>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section15`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection15Material(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection15Id: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection15MaterialResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section15/${sdsSection15Id}/material`,
      form,
      authHeaders(token)
    );
  },
  async adminCreateAdminSdsSection15Cas(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection15Id: number,
    materialId: number
  ) {
    const form = new FormData();
    return axios.post<CreateAdminSdsSection15CasResponse>(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section15/${sdsSection15Id}/material/${materialId}/cas`,
      form,
      authHeaders(token)
    );
  },

  async adminDeleteAdminSdsProduct(
    token: string,
    sdsId: string,
    productId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${productId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection1Manufacturer(
    token: string,
    sdsId: string,
    sdsProductId: number,
    manufacturerId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section1/manufacturer/${manufacturerId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection1Importer(
    token: string,
    sdsId: string,
    sdsProductId: number,
    importerId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section1/importer/${importerId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection2ReproductiveToxicity(
    token: string,
    sdsId: string,
    sdsProductId: number,
    toxicityId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section2/ghs/reproductive/toxicity/${toxicityId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection2SingleExposure(
    token: string,
    sdsId: string,
    sdsProductId: number,
    exposureId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section2/ghs/single/exposure/${exposureId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection2RepeatedExposure(
    token: string,
    sdsId: string,
    sdsProductId: number,
    exposureId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section2/ghs/repeated/exposure/${exposureId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection3(
    token: string,
    sdsId: string,
    sdsProductId: number,
    section3Id: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section3/${section3Id}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection8(
    token: string,
    sdsId: string,
    section8Id: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/section8/${section8Id}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection8ACGIH(
    token: string,
    sdsId: string,
    sdsProductId: number,
    section8Id: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/acgih/${section8Id}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection8ACGIHMaterial(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8ACGIHId: number,
    materialId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/acgih/${sdsSection8ACGIHId}/material/${materialId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection8JSOH(
    token: string,
    sdsId: string,
    sdsProductId: number,
    section8Id: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/jsoh/${section8Id}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection8JSOHMaterial(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8JSOHId: number,
    materialId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/jsoh/${sdsSection8JSOHId}/material/${materialId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection8DNELDMEL(
    token: string,
    sdsId: string,
    sdsProductId: number,
    section8Id: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/dnel_dmel/${section8Id}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection8DNELDMELMaterial(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection8DNELDMELId: number,
    materialId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section8/dnel_dmel/${sdsSection8DNELDMELId}/material/${materialId}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection9(
    token: string,
    sdsId: string,
    sdsProductId: number,
    section9Id: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section9/${section9Id}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection15(
    token: string,
    sdsId: string,
    sdsProductId: number,
    section15Id: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section15/${section15Id}`,
      authHeaders(token)
    );
  },
  async adminDeleteAdminSdsSection15Material(
    token: string,
    sdsId: string,
    sdsProductId: number,
    sdsSection15Id: number,
    materialId: number
  ) {
    return axios.delete(
      `${apiUrl}/api/v1/admin/sdses/${sdsId}/product/${sdsProductId}/section15/${sdsSection15Id}/material/${materialId}`,
      authHeaders(token)
    );
  },
};
