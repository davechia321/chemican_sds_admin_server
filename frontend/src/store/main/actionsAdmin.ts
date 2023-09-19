import {
  AdminCreateDynamicListRequestBody,
  AdminUpdateDynamicListRequestBody,
} from '@/interfaces/api/admin/dynamicList';
import { AdminUpdateSdsRequestBody } from '@/interfaces/api/admin/sds';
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
  commitRemoveNotification,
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
  async actionAdminRegenerateActivationMail(
    context: MainContext,
    payload: { email: string }
  ) {
    const notificationActivating = {
      content: 'アクティベーションメールを送信しています。',
      showProgress: true,
    };
    const notificationActivated = {
      content:
        'アクティベーションメールの送信が完了しました。24時間以内にアカウントをアクティベーションをしてください。',
      showProgress: false,
    };
    try {
      commitAddNotification(context, notificationActivating);
      console.log(payload);
      await adminApi.adminRegenerateActivationMail({ email: payload.email });
      commitRemoveNotification(context, notificationActivating);
      commitAddNotification(context, notificationActivated);
    } catch (error) {
      commitRemoveNotification(context, notificationActivating);
      commitAddNotification(context, {
        color: 'error',
        content:
          '処理中にエラーが発生しました。運営へご連絡をお願いいたします。',
      });
    }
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
  async actionAdminUpdateSdsTypeAndAssistantLogStart(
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
      const response = await adminApi.updateAdminSdsTypeAndAssistantLogStart(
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
  async actionAdminGetDynamicLists(
    context: MainContext,
    payload: {
      page: number;
      limit: number;
      companyId: string;
    }
  ) {
    try {
      return await adminApi.adminGetDynamicLists(
        context.state.token,
        payload.page,
        payload.limit,
        payload.companyId
      );
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionAdminCreateDynamicList(
    context: MainContext,
    payload: AdminCreateDynamicListRequestBody
  ) {
    try {
      const response = await adminApi.adminCreateDynamicList(
        context.state.token,
        payload
      );
      if (response) {
        commitAddNotification(context, {
          content: '動的リストを作成しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionAdminUpdateDynamicList(
    context: MainContext,
    payload: {
      id: number;
      payload: AdminUpdateDynamicListRequestBody;
    }
  ) {
    try {
      const response = await adminApi.adminUpdateDynamicList(
        context.state.token,
        payload.id,
        payload.payload
      );
      if (response) {
        commitAddNotification(context, {
          content: '動的リストを更新しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionAdminDeleteDynamicList(
    context: MainContext,
    payload: {
      id: number;
    }
  ) {
    try {
      const response = await adminApi.adminDeleteDynamicList(
        context.state.token,
        payload.id
      );
      if (response) {
        commitAddNotification(context, {
          content: '動的リストを削除しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionAdminGetCompanies(
    context: MainContext,
    payload: {
      page: number;
      limit: number;
    }
  ) {
    try {
      const response = await adminApi.adminGetCompanies(
        context.state.token,
        payload.page,
        payload.limit
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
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
  async actionAdminUpdateAssistantLogCrossCheckToAssistantDone(
    context: MainContext,
    payload: {
      assistantLogCrossCheckId: number;
    }
  ) {
    try {
      const response =
        await adminApi.adminUpdateAssistantLogCrossCheckToAssistantDone(
          context.state.token,
          payload.assistantLogCrossCheckId
        );
      commitAddNotification(context, {
        content: 'ダブルチェック前SDSにステータス変更しました',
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
  async actionAdminUpdateAssistantLogCrossCheckToAssistantChecking(
    context: MainContext,
    payload: {
      assistantLogCrossCheckId: number;
      userId: string;
      sdsId: string;
      comment: string;
    }
  ) {
    try {
      const response =
        await adminApi.adminUpdateAssistantLogCrossCheckToAssistantChecking(
          context.state.token,
          payload.assistantLogCrossCheckId,
          payload.userId,
          payload.sdsId,
          payload.comment
        );
      commitAddNotification(context, {
        content: '作業中SDSにステータス変更しました',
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
  async actionAdminGetSdsCrossCheckComments(
    context: MainContext,
    payload: {
      sdsUuid: string;
    }
  ) {
    try {
      const response = await adminApi.getAdminSdsCrossCheckComments(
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
  async actionAdminCreateSdsProduct(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsProduct(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection1Manufacturer(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection1Manufacturer(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection1Importer(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection1Importer(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection2GhsReproductiveToxicity(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection2ReproductiveToxicity(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection2GhsSingleExposure(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection2SingleExposure(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection2GhsRepeatedExposure(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection2RepeatedExposure(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection3(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection3(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection3Cas(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection3Id: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection3Cas(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection3Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8(
    context: MainContext,
    payload: {
      sdsId: string;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8(
        context.state.token,
        payload.sdsId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8ACGIH(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8ACGIH(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8ACGIHMaterial(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8ACGIHId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8ACGIHMaterial(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8ACGIHId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8ACGIHCas(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8ACGIHId: number;
      sdsSection8ACGIHMaterialId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8ACGIHCas(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8ACGIHId,
        payload.sdsSection8ACGIHMaterialId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8JSOH(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8JSOH(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8JSOHMaterial(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8JSOHId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8JSOHMaterial(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8JSOHId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8JSOHCas(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8JSOHId: number;
      sdsSection8JSOHMaterialId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8JSOHCas(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8JSOHId,
        payload.sdsSection8JSOHMaterialId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8DNELDMEL(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8DNELDMEL(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8DNELDMELMaterial(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8DNELDMELId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8DNELDMELMaterial(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8DNELDMELId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection8DNELDMELCas(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8DNELDMELId: number;
      sdsSection8DNELDMELMaterialId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection8DNELDMELCas(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8DNELDMELId,
        payload.sdsSection8DNELDMELMaterialId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection9(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection9(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection15(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      applicable: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection15(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.applicable
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection15Material(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection15Id: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection15Material(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection15Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminCreateSdsSection15Cas(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection15Id: number;
      sdsSection15MaterialId: number;
    }
  ) {
    try {
      return await adminApi.adminCreateAdminSdsSection15Cas(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection15Id,
        payload.sdsSection15MaterialId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsProduct(
    context: MainContext,
    payload: {
      sdsId: string;
      productId: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsProduct(
        context.state.token,
        payload.sdsId,
        payload.productId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection1Manufacturer(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      manufacturerId: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection1Manufacturer(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.manufacturerId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection1Importer(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      importerId: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection1Importer(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.importerId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection2GhsReproductiveToxicity(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section2Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection2ReproductiveToxicity(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section2Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection2GhsSingleExposure(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section2Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection2SingleExposure(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section2Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection2GhsRepeatedExposure(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section2Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection2RepeatedExposure(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section2Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection3(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section3Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection3(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section3Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection8(
    context: MainContext,
    payload: {
      sdsId: string;
      section8Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection8(
        context.state.token,
        payload.sdsId,
        payload.section8Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection8ACGIH(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section8Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection8ACGIH(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section8Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection8ACGIHMaterial(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8ACGIHId: number;
      materialId: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection8ACGIHMaterial(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8ACGIHId,
        payload.materialId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection8JSOH(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section8Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection8JSOH(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section8Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection8JSOHMaterial(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8JSOHId: number;
      materialId: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection8JSOHMaterial(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8JSOHId,
        payload.materialId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection8DNELDMEL(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section8Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection8DNELDMEL(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section8Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection8DNELDMELMaterial(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection8DNELDMELId: number;
      materialId: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection8DNELDMELMaterial(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection8DNELDMELId,
        payload.materialId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection9(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section9Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection9(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section9Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection15(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      section15Id: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection15(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.section15Id
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
    }
  },
  async actionAdminDeleteSdsSection15Material(
    context: MainContext,
    payload: {
      sdsId: string;
      sdsProductId: number;
      sdsSection15Id: number;
      materialId: number;
    }
  ) {
    try {
      return await adminApi.adminDeleteAdminSdsSection15Material(
        context.state.token,
        payload.sdsId,
        payload.sdsProductId,
        payload.sdsSection15Id,
        payload.materialId
      );
    } catch (err) {
      commitAddNotification(context, {
        content: 'データの作成に失敗しました',
        color: 'error',
      });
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
export const dispatchAdminRegenerateActivationMail = dispatch(
  actionsAdmin.actionAdminRegenerateActivationMail
);
export const dispatchAdminGetSds = dispatch(actionsAdmin.actionAdminGetSds);
export const dispatchGetAdminSdses = dispatch(actionsAdmin.actionGetAdminSdses);
export const dispatchGetAdminAssistantLogsWithSds = dispatch(
  actionsAdmin.actionGetAdminAssistantLogsWithSds
);
export const dispatchAdminGetAssistantLogCrossChecksWithSds = dispatch(
  actionsAdmin.actionAdminGetAssistantLogCrossChecksWithSds
);
export const dispatchAdminUpdateSds = dispatch(
  actionsAdmin.actionAdminUpdateSds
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
export const dispatchAdminUpdateSdsTypeAndAssistantLogStart = dispatch(
  actionsAdmin.actionAdminUpdateSdsTypeAndAssistantLogStart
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
export const dispatchUpdateAdminSdsCrossCheckingToAssistantDone = dispatch(
  actionsAdmin.actionAdminUpdateAssistantLogCrossCheckToAssistantDone
);
export const dispatchUpdateAdminSdsCrossCheckingToAssistantChecking = dispatch(
  actionsAdmin.actionAdminUpdateAssistantLogCrossCheckToAssistantChecking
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
export const dispatchAdminGetDynamicLists = dispatch(
  actionsAdmin.actionAdminGetDynamicLists
);
export const dispatchAdminCreateDynamicList = dispatch(
  actionsAdmin.actionAdminCreateDynamicList
);
export const dispatchAdminUpdateDynamicList = dispatch(
  actionsAdmin.actionAdminUpdateDynamicList
);
export const dispatchAdminDeleteDynamicList = dispatch(
  actionsAdmin.actionAdminDeleteDynamicList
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
export const dispatchAdminGetSdsCrossCheckComments = dispatch(
  actionsAdmin.actionAdminGetSdsCrossCheckComments
);
export const dispatchAdminDeleteSdses = dispatch(
  actionsAdmin.actionDeleteSdses
);
export const dispatchCreateAdminProduct = dispatch(
  actionsAdmin.actionAdminCreateSdsProduct
);
export const dispatchCreateAdminSection1Manufacturer = dispatch(
  actionsAdmin.actionAdminCreateSdsSection1Manufacturer
);
export const dispatchCreateAdminSection1Importer = dispatch(
  actionsAdmin.actionAdminCreateSdsSection1Importer
);
export const dispatchCreateAdminSection2GhsReproductiveToxicity = dispatch(
  actionsAdmin.actionAdminCreateSdsSection2GhsReproductiveToxicity
);
export const dispatchCreateAdminSection2GhsRepeatedExposure = dispatch(
  actionsAdmin.actionAdminCreateSdsSection2GhsRepeatedExposure
);
export const dispatchCreateAdminSection2GhsSingleExposure = dispatch(
  actionsAdmin.actionAdminCreateSdsSection2GhsSingleExposure
);
export const dispatchCreateAdminSection3 = dispatch(
  actionsAdmin.actionAdminCreateSdsSection3
);
export const dispatchCreateAdminSection3Cas = dispatch(
  actionsAdmin.actionAdminCreateSdsSection3Cas
);
export const dispatchCreateAdminSection8 = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8
);
export const dispatchCreateAdminSection8ACGIH = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8ACGIH
);
export const dispatchCreateAdminSection8ACGIHMaterial = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8ACGIHMaterial
);
export const dispatchCreateAdminSection8ACGIHCas = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8ACGIHCas
);
export const dispatchCreateAdminSection8JSOH = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8JSOH
);
export const dispatchCreateAdminSection8JSOHMaterial = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8JSOHMaterial
);
export const dispatchCreateAdminSection8JSOHCas = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8JSOHCas
);
export const dispatchCreateAdminSection8DNELDMEL = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8DNELDMEL
);
export const dispatchCreateAdminSection8DNELDMELMaterial = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8DNELDMELMaterial
);
export const dispatchCreateAdminSection8DNELDMELCas = dispatch(
  actionsAdmin.actionAdminCreateSdsSection8DNELDMELCas
);
export const dispatchCreateAdminSection9 = dispatch(
  actionsAdmin.actionAdminCreateSdsSection9
);
export const dispatchCreateAdminSection15 = dispatch(
  actionsAdmin.actionAdminCreateSdsSection15
);
export const dispatchCreateAdminSection15Material = dispatch(
  actionsAdmin.actionAdminCreateSdsSection15Material
);
export const dispatchCreateAdminSection15Cas = dispatch(
  actionsAdmin.actionAdminCreateSdsSection15Cas
);
export const dispatchDeleteAdminProduct = dispatch(
  actionsAdmin.actionAdminDeleteSdsProduct
);
export const dispatchDeleteAdminSection1Manufacturer = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection1Manufacturer
);
export const dispatchDeleteAdminSection1Importer = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection1Importer
);
export const dispatchDeleteAdminSection2GhsReproductiveToxicity = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection2GhsReproductiveToxicity
);
export const dispatchDeleteAdminSection2GhsRepeatedExposure = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection2GhsRepeatedExposure
);
export const dispatchDeleteAdminSection2GhsSingleExposure = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection2GhsSingleExposure
);
export const dispatchDeleteAdminSection3 = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection3
);
export const dispatchDeleteAdminSection8 = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection8
);
export const dispatchDeleteAdminSection8ACGIH = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection8ACGIH
);
export const dispatchDeleteAdminSection8ACGIHMaterial = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection8ACGIHMaterial
);
export const dispatchDeleteAdminSection8JSOH = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection8JSOH
);
export const dispatchDeleteAdminSection8JSOHMaterial = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection8JSOHMaterial
);
export const dispatchDeleteAdminSection8DNELDMEL = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection8DNELDMEL
);
export const dispatchDeleteAdminSection8DNELDMELMaterial = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection8DNELDMELMaterial
);
export const dispatchDeleteAdminSection9 = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection9
);
export const dispatchDeleteAdminSection15 = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection15
);
export const dispatchDeleteAdminSection15Material = dispatch(
  actionsAdmin.actionAdminDeleteSdsSection15Material
);
