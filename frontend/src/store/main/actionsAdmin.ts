import { UpdateAdminSdsRequestBody } from '@/interfaces/api/admin/company';
import {
  AdminUpdateSdsRequestBody,
  UpdateAdminSdsSection8RequestBody,
} from '@/interfaces/api/admin/sds';
import {
  AdminCreateUserRequestBody,
  AdminUpdateUserRequestBody,
} from '@/interfaces/api/admin/user';
import { adminApi } from '@/lib/api/admin';
import { NewUser } from '@/lib/constructor/vuex/user';
import router from '@/router';
import {
  dispatchCheckApiError,
  dispatchGetCompany,
  dispatchGetUserProfile,
} from '@/store/main/actionsMain';
import { MainState } from '@/store/main/state';
import { removeLocalToken, saveLocalToken } from '@/utils';
import { getStoreAccessors } from 'typesafe-vuex';
import { ActionContext } from 'vuex';
import { State } from '../state';
import {
  commitAddNotification,
  commitSetLogInError,
  commitSetLoggedIn,
  commitSetToken,
  commitSetUserProfile,
} from './mutations';

export type MainContext = ActionContext<MainState, State>;

export const actionsAdmin = {
  async actionAdminLogIn(
    context: MainContext,
    payload: { username: string; password: string }
  ) {
    try {
      const response = await adminApi.adminLogInGetToken(
        payload.username,
        payload.password
      );
      const token = response.data.access_token;
      if (token) {
        saveLocalToken(token);
        commitSetToken(context, token);
        commitSetLoggedIn(context, true);
        commitSetLogInError(context, false);
        await dispatchGetUserProfile(context);
        await dispatchGetCompany(context, {
          companyId: context.state.userProfile?.company_id ?? '',
        });
        // 2023/04/21 一旦コメントアウト
        /* await dispatchGetPaymentMethods(context, {
          companyId: context.state.userProfile?.company_id ?? '',
        }); */
        await dispatchRouteAdminLoggedIn(context);
        commitAddNotification(context, {
          content: 'ログインに成功しました。',
          color: 'success',
        });
      } else {
        await dispatchAdminLogOut(context);
      }
    } catch (err) {
      commitAddNotification(context, {
        content:
          'ログインに失敗しました。メールアドレスまたはパスワードを再度ご確認ください。',
        color: 'error',
      });
      commitSetLogInError(context, true);
      await dispatchAdminLogOut(context);
    }
  },
  async actionRemoveAdminLogIn(context: MainContext) {
    removeLocalToken();
    commitSetToken(context, '');
    commitSetLoggedIn(context, false);
    commitSetUserProfile(context, { ...NewUser });
  },
  async actionAdminLogOut(context: MainContext) {
    await dispatchRemoveAdminLogIn(context);
    await dispatchRouteAdminLogOut(context);
  },
  actionRouteAdminLoggedIn(context: MainContext) {
    if (
      router.currentRoute.path === '/admin/login/' ||
      router.currentRoute.path === '/admin/login'
    ) {
      router.push({ name: 'adminSdsBeforeStart' });
    }
  },
  actionRouteAdminLogOut(context: MainContext) {
    router.push({ name: 'admin-login' });
  },
  async actionGetAdminSdses(
    context: MainContext,
    payload: {
      page: number;
      limit: number;
      showDeletedSds: boolean;
      keywordList: Array<string>;
      statusIdList?: Array<number>;
    }
  ) {
    try {
      const response = await adminApi.getAdminSdses(
        context.state.token,
        payload.page,
        payload.limit,
        payload.showDeletedSds,
        payload.keywordList,
        payload.statusIdList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionGetAdminAssistantLogsWithSds(
    context: MainContext,
    payload: {
      userId: string;
      page: number;
      limit: number;
      showDeletedSds: boolean;
      statusIdList: Array<number>;
    }
  ) {
    try {
      const response = await adminApi.getAdminAssistantLogsWithSds(
        context.state.token,
        payload.userId,
        payload.page,
        payload.limit,
        payload.showDeletedSds,
        payload.statusIdList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionAdminGetAssistantLogCrossChecksWithSds(
    context: MainContext,
    payload: {
      userId: string;
      page: number;
      limit: number;
      showDeletedSds: boolean;
      statusIdList: Array<number>;
    }
  ) {
    try {
      const response = await adminApi.adminGetAssistantLogCrossChecksWithSds(
        context.state.token,
        payload.userId,
        payload.page,
        payload.limit,
        payload.showDeletedSds,
        payload.statusIdList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionAdminGetSds(
    context: MainContext,
    payload: {
      fileUuid: string;
    }
  ) {
    try {
      const response = await adminApi.getAdminSds(
        context.state.token,
        payload.fileUuid
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionAdminUpdateSdsType(
    context: MainContext,
    payload: {
      id: number;
      sds_id: string;
      language_id: number;
      fee: number;
      is_embedded: boolean;
    }
  ) {
    try {
      const response = await adminApi.updateAdminSdsType(
        context.state.token,
        payload.id,
        payload.sds_id,
        payload.language_id,
        payload.fee,
        payload.is_embedded
      );
      commitAddNotification(context, {
        content: '再仕分け結果を確定しました',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content: '再仕分け結果の変更に失敗しました。',
        color: 'error',
      });
      return error.response;
    }
  },

  async actionAdminDeleteAssistantLogs(
    context: MainContext,
    payload: {
      assistantLogId: number;
    }
  ) {
    try {
      const response = await adminApi.updateAdminDeleteAssinstantLogs(
        context.state.token,
        payload.assistantLogId
      );
      commitAddNotification(context, {
        content: '作業ログを変更しました。',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content: '作業ログ変更に失敗しました。',
        color: 'error',
      });
      return error.response;
    }
  },

  async actionAdminCreateAssistantLogsAssort(
    context: MainContext,
    payload: {
      userId: string;
      sdsId: string;
      comment: string;
    }
  ) {
    try {
      const response = await adminApi.adminCreateAssinstantLogsAssort(
        context.state.token,
        payload.userId,
        payload.sdsId,
        payload.comment
      );
      commitAddNotification(context, {
        content: 'コメントを保存しました。',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content: 'コメントを保存に失敗しました。',
        color: 'error',
      });
      return error.response;
    }
  },

  async actionAdminCreateAssistantLogsCannotAnalysis(
    context: MainContext,
    payload: {
      userId: string;
      sdsId: string;
      comment: string;
    }
  ) {
    try {
      const response = await adminApi.adminCreateAssinstantLogsCannotAnalysis(
        context.state.token,
        payload.userId,
        payload.sdsId,
        payload.comment
      );
      commitAddNotification(context, {
        content: '分析不可コメントを保存しました。',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content: '分析不可コメントを保存に失敗しました。',
        color: 'error',
      });
      return error.response;
    }
  },

  async actionAdminUpdateSdsStatusId(
    context: MainContext,
    payload: {
      fileUuid: string;
      statusId: number;
      message: string;
    }
  ) {
    try {
      const response = await adminApi.updateAdminSdsStatusId(
        context.state.token,
        payload.fileUuid,
        payload.statusId
      );
      commitAddNotification(context, {
        content: payload.message,
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          'ステータス変更に失敗しました。ファイルが削除されたか、他の人が作業を開始しています',
        color: 'error',
      });
      return error.response;
    }
  },

  async actionAdminUpdateSdsSection8(
    context: MainContext,
    payload: {
      sdsId: string;
      form: UpdateAdminSdsSection8RequestBody;
    }
  ) {
    try {
      const response = await adminApi.updateAdminSdsSection8(
        context.state.token,
        payload.sdsId,
        payload.form
      );
      commitAddNotification(context, {
        content:
          'Excelファイルを受け付けました。結果が表示されるまで少々お待ちください。',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          'アップロードに失敗しました。ファイルが削除されたか、他の人が作業を開始しています',
        color: 'error',
      });
      // @ts-ignore
      return error.response;
    }
  },

  async actionUpdateAdminSdsWorkingStart(
    context: MainContext,
    payload: {
      sdsId: string;
    }
  ) {
    try {
      const response = await adminApi.updateAdminSdsWorkingStart(
        context.state.token,
        payload.sdsId
      );
      commitAddNotification(context, {
        content: '入力作業を開始しました',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          '作業開始に失敗しました。ファイルが削除されたか、他の人が作業を開始しています',
        color: 'error',
      });
    }
  },

  async actionUpdateAdminSdsWorkingEnd(
    context: MainContext,
    payload: {
      assistantLogId: number;
    }
  ) {
    try {
      const response = await adminApi.updateAdminSdsWorkingEnd(
        context.state.token,
        payload.assistantLogId
      );
      commitAddNotification(context, {
        content: '入力作業を完了しました',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          '作業完了処理に失敗しました。ファイルが削除されたか、他の人が作業を完了しています',
        color: 'error',
      });
    }
  },

  async actionUpdateAdminSdsCrossCheckingStart(
    context: MainContext,
    payload: {
      sdsId: string;
    }
  ) {
    try {
      const response = await adminApi.updateAdminSdsCrossCheckingStart(
        context.state.token,
        payload.sdsId
      );
      commitAddNotification(context, {
        content: '作業開始しました',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          '作業開始に失敗しました。ファイルが削除されたか、他の人が作業を開始しています',
        color: 'error',
      });
    }
  },
  async actionAdminGetUsers(
    context: MainContext,
    payload: {
      page: number;
      limit: number;
    }
  ) {
    try {
      return await adminApi.adminGetUsers(
        context.state.token,
        payload.page,
        payload.limit
      );
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionAdminCreateUser(
    context: MainContext,
    payload: {
      payload: AdminCreateUserRequestBody;
    }
  ) {
    try {
      const response = await adminApi.adminCreateUser(
        context.state.token,
        payload.payload
      );
      if (response) {
        commitAddNotification(context, {
          content: 'ユーザーを招待しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionAdminUpdateUser(
    context: MainContext,
    payload: {
      userId: string;
      payload: AdminUpdateUserRequestBody;
    }
  ) {
    try {
      const response = await adminApi.adminUpdateUser(
        context.state.token,
        payload.userId,
        payload.payload
      );
      if (response) {
        commitAddNotification(context, {
          content: 'ユーザーデータを更新しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionAdminDeleteUser(
    context: MainContext,
    payload: {
      userId: string;
    }
  ) {
    try {
      const response = await adminApi.adminDeleteUser(
        context.state.token,
        payload.userId
      );
      if (response) {
        commitAddNotification(context, {
          content: 'ユーザーを削除しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionAdminGetCompanies(context: MainContext) {
    try {
      const response = await adminApi.adminGetCompanies(context.state.token);

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionAdminUpdateSdsByExcel(
    context: MainContext,
    payload: {
      fileUuid: string;
      form: UpdateAdminSdsRequestBody;
    }
  ) {
    try {
      const response = await adminApi.updateAdminSdsByExcel(
        context.state.token,
        payload.fileUuid,
        payload.form
      );
      commitAddNotification(context, {
        content:
          'Excelファイルを受け付けました。結果が表示されるまで少々お待ちください。',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          'アップロードに失敗しました。ファイルが削除されたか、他の人が作業を開始しています',
        color: 'error',
      });
      return error.response;
    }
  },

  async actionAdminUpdateSds(
    context: MainContext,
    payload: {
      sdsId: string;
      form: AdminUpdateSdsRequestBody;
    }
  ) {
    try {
      const response = await adminApi.adminUpdateSds(
        context.state.token,
        payload.sdsId,
        payload.form
      );
      commitAddNotification(context, {
        content: '更新しました',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          '処理に失敗しました。ページを更新して、再度実行をお願いいたします。',
        color: 'error',
      });
    }
  },

  async actionAdminUpdateAssistantLogCrossCheckEnd(
    context: MainContext,
    payload: {
      assistantLogCrossCheckId: number;
    }
  ) {
    try {
      const response = await adminApi.adminUpdateAssistantLogCrossCheckEnd(
        context.state.token,
        payload.assistantLogCrossCheckId
      );
      commitAddNotification(context, {
        content: '更新しました',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          '処理に失敗しました。ページを更新して、再度実行をお願いいたします。',
        color: 'error',
      });
    }
  },
  async actionAdminCreateCompany(
    context: MainContext,
    payload: {
      first_name: string;
      last_name: string;
      middle_name: string;
      email: string;
      password: string;
      company_name: string;
      phone: string;
      department: string;
      position: string;
      plan_id: number;
    }
  ) {
    try {
      return await adminApi.adminCreateCompany(context.state.token, payload);
    } catch (err) {
      commitAddNotification(context, {
        content: '登録に失敗しました。',
        color: 'error',
      });
    }
  },

  async actionAdminGetSdsPdf(
    context: MainContext,
    payload: {
      companyId: string;
      fileUuid: string;
    }
  ) {
    try {
      const response = await adminApi.getAdminSdsPdf(
        context.state.token,
        payload.companyId,
        payload.fileUuid
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionGetSdsAssortLogs(
    context: MainContext,
    payload: {
      sdsUuid: string;
    }
  ) {
    try {
      const response = await adminApi.getAdminGetSdsAssortLogs(
        context.state.token,
        payload.sdsUuid
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionDeleteSdses(
    context: MainContext,
    payload: {
      sds_uuid_list: Array<string>;
    }
  ) {
    try {
      const response = await adminApi.deleteSdses(context.state.token, {
        sds_uuid_list: payload.sds_uuid_list,
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
};

const { dispatch } = getStoreAccessors<MainState | any, State>('');

export const dispatchAdminLogIn = dispatch(actionsAdmin.actionAdminLogIn);
export const dispatchAdminLogOut = dispatch(actionsAdmin.actionAdminLogOut);
export const dispatchRemoveAdminLogIn = dispatch(
  actionsAdmin.actionRemoveAdminLogIn
);
export const dispatchRouteAdminLoggedIn = dispatch(
  actionsAdmin.actionRouteAdminLoggedIn
);
export const dispatchRouteAdminLogOut = dispatch(
  actionsAdmin.actionRouteAdminLogOut
);
export const dispatchAdminGetSds = dispatch(actionsAdmin.actionAdminGetSds);
export const dispatchGetAdminSdses = dispatch(actionsAdmin.actionGetAdminSdses);
export const dispatchGetAdminAssistantLogsWithSds = dispatch(
  actionsAdmin.actionGetAdminAssistantLogsWithSds
);
export const dispatchAdminGetAssistantLogCrossChecksWithSds = dispatch(
  actionsAdmin.actionAdminGetAssistantLogCrossChecksWithSds
);
export const dispatchAdminUpdateSdsByExcel = dispatch(
  actionsAdmin.actionAdminUpdateSdsByExcel
);
export const dispatchAdminUpdateSds = dispatch(
  actionsAdmin.actionAdminUpdateSds
);
export const dispatchAdminUpdateSdsSection8 = dispatch(
  actionsAdmin.actionAdminUpdateSdsSection8
);
export const dispatchAdminDeleteAssistantLogs = dispatch(
  actionsAdmin.actionAdminDeleteAssistantLogs
);
export const dispatchAdminCreateAssistantLogsAssort = dispatch(
  actionsAdmin.actionAdminCreateAssistantLogsAssort
);
export const dispatchAdminCreateAssistantLogsCannotAnalysis = dispatch(
  actionsAdmin.actionAdminCreateAssistantLogsCannotAnalysis
);
export const dispatchAdminUpdateSdsStatusId = dispatch(
  actionsAdmin.actionAdminUpdateSdsStatusId
);
export const dispatchAdminUpdateSdsType = dispatch(
  actionsAdmin.actionAdminUpdateSdsType
);
export const dispatchUpdateAdminSdsWorkingStart = dispatch(
  actionsAdmin.actionUpdateAdminSdsWorkingStart
);
export const dispatchUpdateAdminSdsWorkingEnd = dispatch(
  actionsAdmin.actionUpdateAdminSdsWorkingEnd
);
export const dispatchUpdateAdminSdsCrossCheckingStart = dispatch(
  actionsAdmin.actionUpdateAdminSdsCrossCheckingStart
);
export const dispatchUpdateAdminSdsCrossCheckingEnd = dispatch(
  actionsAdmin.actionAdminUpdateAssistantLogCrossCheckEnd
);
export const dispatchAdminGetUsers = dispatch(actionsAdmin.actionAdminGetUsers);
export const dispatchAdminCreateUser = dispatch(
  actionsAdmin.actionAdminCreateUser
);
export const dispatchAdminUpdateUser = dispatch(
  actionsAdmin.actionAdminUpdateUser
);
export const dispatchAdminDeleteUser = dispatch(
  actionsAdmin.actionAdminDeleteUser
);
export const dispatchAdminGetCompanies = dispatch(
  actionsAdmin.actionAdminGetCompanies
);
export const dispatchAdminCreateCompany = dispatch(
  actionsAdmin.actionAdminCreateCompany
);
export const dispatchAdminGetSdsPdf = dispatch(
  actionsAdmin.actionAdminGetSdsPdf
);
export const dispatchAdminGetSdsAssortLogs = dispatch(
  actionsAdmin.actionGetSdsAssortLogs
);
export const dispatchAdminDeleteSdses = dispatch(
  actionsAdmin.actionDeleteSdses
);
