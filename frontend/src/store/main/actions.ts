import {
  CompanySubscriptionScheduleCreateRequestBody,
  CompanySubscriptionScheduleUpdateRequestBody,
  CompanyUpdateRequestBody,
  CompanyUpdateRequestParams,
  CompanyUserCreateRequestBody,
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
  DemoRequestBody,
  UpdateAdminSdsSection8RequestBody,
} from '@/interfaces/api/sds';
import { StripePaymentMethodResponseUnit } from '@/interfaces/api/stripe';
import {
  AdminCreateUserRequestBody,
  AdminUpdateUserRequestBody,
} from '@/interfaces/api/user';
import { generalApi } from '@/lib/api/general';
import { adminApi } from '@/lib/api/admin';
import { NewCompany } from '@/lib/constructor/vuex/company';
import { NewPaymentMethod } from '@/lib/constructor/vuex/paymentMethod';
import { NewUser } from '@/lib/constructor/vuex/user';
import router from '@/router';
import { getLocalToken, removeLocalToken, saveLocalToken } from '@/utils';
import { AxiosError } from 'axios';
import { getStoreAccessors } from 'typesafe-vuex';
import { ActionContext } from 'vuex';
import { State } from '../state';
import {
  commitAddNotification,
  commitRemoveNotification,
  commitSetCompany,
  commitSetLoggedIn,
  commitSetLogInError,
  commitSetPaymentMethods,
  commitSetToken,
  commitSetUserProfile,
} from './mutations';
import { AppNotification, MainState } from './state';

type MainContext = ActionContext<MainState, State>;

export const actions = {
  async actionPostInquiry(
    context: MainContext,
    payload: {
      payload: InquiryRequestBody;
    }
  ) {
    try {
      const response = await generalApi.inquiry(payload.payload);
      if (response.data) {
        commitAddNotification(context, {
          content:
            '入力されたメールアドレスに資料を送信しました。メールボックスをご確認ください。',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionPostQuoation(
    context: MainContext,
    payload: {
      payload: QuotationRequestBody;
    }
  ) {
    try {
      const response = await generalApi.quotation(payload.payload);
      if (response.data) {
        commitAddNotification(context, {
          content: 'お見積頂きありがとうございます。',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionSignUp(
    context: MainContext,
    payload: {
      name: string;
      email: string;
      password: string;
      company_name: string;
    }
  ) {
    try {
      await generalApi.signUp(payload);
      const response = await generalApi.logInGetToken(
        payload.email,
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
        await dispatchGetPaymentMethods(context, {
          companyId: context.state.userProfile?.company_id ?? '',
        });
        await dispatchRouteLoggedIn(context);
        commitAddNotification(context, {
          content: '新規登録に成功しました。引き続き機能をお使いください。',
          color: 'success',
        });
      } else {
        await dispatchLogOut(context);
      }
    } catch (err) {
      commitSetLogInError(context, true);
      commitAddNotification(context, {
        content:
          '新規登録に失敗しました。このアドレスは登録済みの可能性があります。',
        color: 'error',
      });
      await dispatchLogOut(context);
    }
  },
  async actionLogIn(
    context: MainContext,
    payload: { username: string; password: string }
  ) {
    try {
      const response = await generalApi.logInGetToken(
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
        await dispatchGetPaymentMethods(context, {
          companyId: context.state.userProfile?.company_id ?? '',
        });
        await dispatchRouteLoggedIn(context);
        commitAddNotification(context, {
          content: 'ログインに成功しました。引き続きSDS-OCRをご利用ください。',
          color: 'success',
        });
      } else {
        await dispatchLogOut(context);
      }
    } catch (err) {
      commitAddNotification(context, {
        content:
          'ログインに失敗しました。メールアドレスまたはパスワードを再度ご確認ください。',
        color: 'error',
      });
      commitSetLogInError(context, true);
      await dispatchLogOut(context);
    }
  },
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
        await dispatchGetPaymentMethods(context, {
          companyId: context.state.userProfile?.company_id ?? '',
        });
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
  async actionGetCompany(context: MainContext, payload: { companyId: string }) {
    try {
      const response = await generalApi.getCompany(
        context.state.token,
        payload.companyId
      );
      if (response.data) {
        commitSetCompany(context, {
          uploaded_file_number: context.state.company.uploaded_file_number,
          name: response.data.name,
          uuid: response.data.uuid,
          phone: response.data.phone,
          plan_id: response.data.plan_id,
          customer_id: response.data.customer_id,
          subscription_id: response.data.subscription_id,
          next_paid_at: response.data.next_paid_at,
          subscribed_at: response.data.subscribed_at,
          renewed_at: response.data.renewed_at,
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionUpdateCompany(
    context: MainContext,
    payload: {
      params: CompanyUpdateRequestParams;
      payload: CompanyUpdateRequestBody;
    }
  ) {
    try {
      const response = await generalApi.updateCompany(
        context.state.token,
        payload.params,
        payload.payload
      );
      if (response.data) {
        commitAddNotification(context, {
          content: '企業情報の更新が完了しました',
          color: 'success',
        });
        commitSetCompany(context, {
          uploaded_file_number: context.state.company.uploaded_file_number,
          name: response.data.name,
          uuid: response.data.uuid,
          phone: response.data.phone,
          plan_id: response.data.plan_id,
          customer_id: response.data.customer_id,
          subscription_id: response.data.subscription_id,
          next_paid_at: response.data.next_paid_at,
          subscribed_at: response.data.subscribed_at,
          renewed_at: response.data.renewed_at,
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionDeleteCompany(
    context: MainContext,
    payload: { companyId: string }
  ) {
    try {
      const response = await generalApi.deleteCompany(
        context.state.token,
        payload.companyId
      );
      if (response.data) {
        await dispatchLogOut(context);
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionGetUserProfile(context: MainContext) {
    try {
      const response = await generalApi.getMe(context.state.token);
      if (response.data) {
        commitSetUserProfile(context, {
          uuid: response.data.uuid,
          name: response.data.name,
          email: response.data.email,
          company_id: response.data.company_id,
          is_active: response.data.is_active,
          role_id: response.data.role_id,
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionUpdateUserProfile(context: MainContext, payload) {
    try {
      const loadingNotification = { content: 'saving', showProgress: true };
      commitAddNotification(context, loadingNotification);
      const response = (
        await Promise.all([
          generalApi.updateMe(context.state.token, payload),
          await new Promise((resolve, reject) =>
            // @ts-ignore
            setTimeout(() => resolve(), 500)
          ),
        ])
      )[0];
      commitSetUserProfile(context, {
        uuid: response.data.uuid,
        name: response.data.name,
        email: response.data.email,
        company_id: response.data.company_id,
        is_active: response.data.is_active,
        role_id: response.data.role_id,
      });
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        content: 'ユーザー情報を更新しました。',
        color: 'success',
      });
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionCheckLoggedIn(context: MainContext) {
    if (!context.state.isLoggedIn) {
      let token = context.state.token;
      if (!token) {
        const localToken = getLocalToken();
        if (localToken) {
          commitSetToken(context, localToken);
          token = localToken;
        }
      }
      if (token) {
        try {
          const response = await generalApi.getMe(token);
          await commitSetLoggedIn(context, true);
          await commitSetUserProfile(context, {
            uuid: response.data.uuid,
            name: response.data.name,
            email: response.data.email,
            company_id: response.data.company_id,
            is_active: response.data.is_active,
            role_id: response.data.role_id,
          });
          await dispatchGetCompany(context, {
            companyId: context.state.userProfile?.company_id ?? '',
          });
          await dispatchGetPaymentMethods(context, {
            companyId: context.state.userProfile?.company_id ?? '',
          });
        } catch (error) {
          await dispatchRemoveLogIn(context);
        }
      } else {
        await dispatchRemoveLogIn(context);
      }
    }
  },
  async actionRemoveLogIn(context: MainContext) {
    removeLocalToken();
    commitSetToken(context, '');
    commitSetLoggedIn(context, false);
    commitSetUserProfile(context, { ...NewUser });
    commitSetCompany(context, { ...NewCompany });
    commitSetPaymentMethods(context, [...NewPaymentMethod]);
  },
  async actionRemoveAdminLogIn(context: MainContext) {
    removeLocalToken();
    commitSetToken(context, '');
    commitSetLoggedIn(context, false);
    commitSetUserProfile(context, { ...NewUser });
  },
  async actionLogOut(context: MainContext) {
    await dispatchRemoveLogIn(context);
    await dispatchRouteLogOut(context);
  },
  async actionAdminLogOut(context: MainContext) {
    await dispatchRemoveAdminLogIn(context);
    await dispatchRouteAdminLogOut(context);
  },
  async actionUserLogOut(context: MainContext) {
    await dispatchLogOut(context);
    commitAddNotification(context, {
      content: 'ログアウトしました',
      color: 'success',
    });
  },
  actionRouteLogOut(context: MainContext) {
    router.push({ name: 'login' });
  },
  actionRouteAdminLogOut(context: MainContext) {
    router.push({ name: 'admin-login' });
  },
  async actionCheckApiError(context: MainContext, payload: AxiosError) {
    if (payload.response!.status === 401 || payload.response!.status === 403) {
      commitAddNotification(context, {
        content: 'トークンの有効期限が切れました再度ログインしてください。',
        color: 'error',
      });
      await dispatchLogOut(context);
    }
  },
  actionRouteLoggedIn(context: MainContext) {
    if (
      router.currentRoute.path === '/login' ||
      router.currentRoute.path === '/signup'
    ) {
      router.push({ name: 'sdsList' });
    }
  },
  actionRouteAdminLoggedIn(context: MainContext) {
    if (
      router.currentRoute.path === '/admin/login/' ||
      router.currentRoute.path === '/admin/login'
    ) {
      router.push({ name: 'adminSdsBeforeStart' });
    }
  },
  async removeNotification(
    context: MainContext,
    payload: { notification: AppNotification; timeout: number }
  ) {
    return new Promise((resolve, reject) => {
      setTimeout(() => {
        commitRemoveNotification(context, payload.notification);
        resolve(true);
      }, payload.timeout);
    });
  },
  async passwordRecovery(context: MainContext, payload: { username: string }) {
    const loadingNotification = {
      content: '入力されたメールアドレスをチェックしています。',
      showProgress: true,
    };

    try {
      commitAddNotification(context, loadingNotification);
      await generalApi.passwordRecovery(payload.username);
      commitRemoveNotification(context, loadingNotification);

      commitAddNotification(context, {
        content:
          '入力されたメールアドレスにパスワード再発行のメールを送信しました。',
        color: 'success',
      });

      await dispatchLogOut(context);
    } catch (error) {
      commitAddNotification(context, {
        color: 'error',
        content: 'メールアドレスが正しくありません。',
      });
    }
  },
  async resetPassword(
    context: MainContext,
    payload: { password: string; token: string }
  ) {
    const loadingNotification = {
      content: 'パスワードをリセットしています',
      showProgress: true,
    };
    try {
      commitAddNotification(context, loadingNotification);
      const response = (
        await Promise.all([
          generalApi.resetPassword(payload.password, payload.token),
          await new Promise((resolve, reject) =>
            // @ts-ignore
            setTimeout(() => resolve(), 500)
          ),
        ])
      )[0];
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        content: 'パスワードのリセット処理が完了しました',
        color: 'success',
      });
      await dispatchLogOut(context);
    } catch (error) {
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        color: 'error',
        content:
          'パスワードのリセット処理中にエラーが発生しました。時間をおいて再度リセットをお願いいたします。',
      });
    }
  },
  async actionGetPaymentMethods(
    context: MainContext,
    payload: { companyId: string }
  ) {
    try {
      const response = await generalApi.getPaymentMethods(
        context.state.token,
        payload.companyId
      );
      if (response.data as Array<StripePaymentMethodResponseUnit>) {
        commitSetPaymentMethods(context, [...response.data.data]);
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionGetSubscription(context: MainContext, companyId: string) {
    try {
      const response = await generalApi.getSubscription(
        context.state.token,
        companyId
      );
      if (response.data) {
        console.log(response.data);
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionCreateSubscriptionSchedule(
    context: MainContext,
    payload: {
      companyId: string;
      payload: CompanySubscriptionScheduleCreateRequestBody;
    }
  ) {
    try {
      const loadingNotification = {
        content: 'サブスクリプション作成中',
        showProgress: true,
      };
      commitAddNotification(context, loadingNotification);
      const response = (
        await Promise.all([
          generalApi.createSubscriptionSchedule(
            context.state.token,
            payload.payload,
            payload.companyId
          ),
          await new Promise((resolve, reject) =>
            // @ts-ignore
            setTimeout(() => resolve(), 500)
          ),
        ])
      )[0];
      await dispatchGetCompany(context, {
        companyId: context.state.userProfile?.company_id ?? '',
      });
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        content: 'セッション作成完了',
        color: 'success',
      });
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionUpdateSubscriptionSchedule(
    context: MainContext,
    payload: {
      payload: CompanySubscriptionScheduleUpdateRequestBody;
      companyId: string;
    }
  ) {
    try {
      const loadingNotification = {
        content: 'サブスクリプション作成中',
        showProgress: true,
      };
      commitAddNotification(context, loadingNotification);
      const response = (
        await Promise.all([
          generalApi.updateSubscriptionSchedule(
            context.state.token,
            payload.payload,
            payload.companyId
          ),
          await new Promise((resolve, reject) =>
            // @ts-ignore
            setTimeout(() => resolve(), 500)
          ),
        ])
      )[0];
      await dispatchGetCompany(context, {
        companyId: context.state.userProfile?.company_id ?? '',
      });
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        content: 'セッション作成完了',
        color: 'success',
      });
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionGetCompanyUser(
    context: MainContext,
    payload: {
      companyId: string;
    }
  ) {
    try {
      return await generalApi.getCompanyUser(
        context.state.token,
        payload.companyId
      );
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionCreateCompanyUser(
    context: MainContext,
    payload: {
      payload: CompanyUserCreateRequestBody;
      companyId: string;
    }
  ) {
    try {
      const response = await generalApi.createCompanyUser(
        context.state.token,
        payload.companyId,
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

  async actionDeleteCompanyUser(
    context: MainContext,
    payload: {
      companyId: string;
      email: string;
    }
  ) {
    try {
      const response = await generalApi.deleteCompanyUser(
        context.state.token,
        payload.companyId,
        payload.email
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

  async actionCreateBillingPortalSession(
    context: MainContext,
    payload: {
      companyId: string;
      payload: CreateBillingPortalSessionRequestBody;
    }
  ) {
    try {
      const response = await generalApi.createBillingPortalSession(
        context.state.token,
        payload.companyId,
        payload.payload
      );
      if (response) {
        console.log(response);
        return response;
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionPostDemo(
    context: MainContext,
    payload: {
      payload: DemoRequestBody;
    }
  ) {
    try {
      commitAddNotification(context, {
        content: 'Processing the sds file. Please wait for a few minutes.',
        color: 'success',
      });
      const response = await generalApi.postDemo(payload.payload);
      if (response) {
        return response;
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetCompanySds(
    context: MainContext,
    payload: {
      companyId: string;
      sdsId: string;
    }
  ) {
    try {
      const response = await generalApi.getCompanySds(
        context.state.token,
        payload.companyId,
        payload.sdsId
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetCompanySdses(
    context: MainContext,
    payload: {
      companyId: string;
      page: number;
      limit: number;
      keywordList: Array<string>;
      statusIdList?: Array<number>;
    }
  ) {
    try {
      const response = await generalApi.getCompanySdses(
        context.state.token,
        payload.companyId,
        payload.page,
        payload.limit,
        payload.keywordList,
        payload.statusIdList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetCompanySdsesAsExcel(
    context: MainContext,
    payload: {
      companyId: string;
      statusIdList: Array<number>;
    }
  ) {
    try {
      const response = await generalApi.getCompanySdsesAsExcel(
        context.state.token,
        payload.companyId,
        payload.statusIdList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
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
      const response = await generalApi.getAdminSdses(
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

  async actionGetCompanySdsesCount(
    context: MainContext,
    payload: {
      companyId: string;
      statusIdList?: Array<number>;
      keywordList: Array<string>;
    }
  ) {
    try {
      const response = await generalApi.getCompanySdsesCount(
        context.state.token,
        payload.companyId,
        payload.keywordList,
        payload.statusIdList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetCompanySdsData(
    context: MainContext,
    payload: {
      companyId: string;
      fileUuid: string;
    }
  ) {
    try {
      const response = await generalApi.getCompanySdsData(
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

  async actionAdminGetCompanySds(
    context: MainContext,
    payload: {
      fileUuid: string;
    }
  ) {
    try {
      const response = await adminApi.getAdminCompanySds(
        context.state.token,
        payload.fileUuid
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionAdminGetCompanySdsData(
    context: MainContext,
    payload: {
      companyId: string;
      fileUuid: string;
    }
  ) {
    try {
      const response = await adminApi.getAdminCompanySdsData(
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

  async actionGetCompanySdsAssortLogs(
    context: MainContext,
    payload: {
      sdsUuid: string;
    }
  ) {
    try {
      const response = await adminApi.getAdminGetCompanySdsAssortLogs(
        context.state.token,
        payload.sdsUuid
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetGcsSignedUrl(
    context: MainContext,
    payload: {
      companyId: string;
      sdsList: Array<CreateCompanySdsRequestUnit>;
    }
  ) {
    try {
      const response = await generalApi.getGcsSignedUrl(
        context.state.token,
        payload.companyId,
        payload.sdsList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionCreateCompanySdses(
    context: MainContext,
    payload: {
      companyId: string;
      sdsList: Array<CreateCompanySdsRequestUnit>;
    }
  ) {
    try {
      const response = await generalApi.createSdses(
        context.state.token,
        payload.companyId,
        payload.sdsList
      );

      return response;
    } catch (error) {
      console.log(error);
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          'アップロードに失敗しました。アップロードの上限数が契約プラン上限数を超えていないかご確認ください。',
        color: 'error',
      });
    }
  },

  async actionDeleteCompanySdses(
    context: MainContext,
    payload: {
      companyId: string;
      form: DeleteCompanySdsesRequestBody;
    }
  ) {
    try {
      const response = await generalApi.deleteCompanySdses(
        context.state.token,
        payload.companyId,
        payload.form
      );
      commitAddNotification(context, {
        content: '選択したファイルを削除しました。',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        // @ts-ignore
        content: error.response.data,
        color: 'error',
      });
    }
  },

  async actionUpdateCompanySds(
    context: MainContext,
    payload: {
      companyId: string;
      fileId: string;
      form: UpdateCompanySdsRequestBody;
    }
  ) {
    try {
      const response = await generalApi.updateCompanySds(
        context.state.token,
        payload.companyId,
        payload.fileId,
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

  async actionAdminUpdateCompanySdsType(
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
      const response = await adminApi.updateAdminCompanySdsType(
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

  async actionAdminUpdateCompanySdsStatusId(
    context: MainContext,
    payload: {
      fileUuid: string;
      statusId: number;
      message: string;
    }
  ) {
    try {
      const response = await adminApi.updateAdminCompanySdsStatusId(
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

  async actionAdminUpdateCompanySds(
    context: MainContext,
    payload: {
      fileUuid: string;
      form: UpdateAdminCompanySdsRequestBody;
    }
  ) {
    try {
      const response = await adminApi.updateAdminCompanySds(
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
      name: string;
      email: string;
      password: string;
      company_name: string;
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
};

const { dispatch } = getStoreAccessors<MainState | any, State>('');

export const dispatchPostInquiry = dispatch(actions.actionPostInquiry);
export const dispatchPostQuotation = dispatch(actions.actionPostQuoation);
export const dispatchCheckApiError = dispatch(actions.actionCheckApiError);
export const dispatchCheckLoggedIn = dispatch(actions.actionCheckLoggedIn);
export const dispatchGetCompany = dispatch(actions.actionGetCompany);
export const dispatchUpdateCompany = dispatch(actions.actionUpdateCompany);
export const dispatchDeleteCompany = dispatch(actions.actionDeleteCompany);
export const dispatchGetPaymentMethods = dispatch(
  actions.actionGetPaymentMethods
);
export const dispatchGetUserProfile = dispatch(actions.actionGetUserProfile);
export const dispatchSignUp = dispatch(actions.actionSignUp);
export const dispatchLogIn = dispatch(actions.actionLogIn);
export const dispatchAdminLogIn = dispatch(actions.actionAdminLogIn);
export const dispatchLogOut = dispatch(actions.actionLogOut);
export const dispatchAdminLogOut = dispatch(actions.actionAdminLogOut);
export const dispatchUserLogOut = dispatch(actions.actionUserLogOut);
export const dispatchRemoveLogIn = dispatch(actions.actionRemoveLogIn);
export const dispatchRemoveAdminLogIn = dispatch(
  actions.actionRemoveAdminLogIn
);
export const dispatchRouteLoggedIn = dispatch(actions.actionRouteLoggedIn);
export const dispatchRouteAdminLoggedIn = dispatch(
  actions.actionRouteAdminLoggedIn
);
export const dispatchRouteLogOut = dispatch(actions.actionRouteLogOut);
export const dispatchRouteAdminLogOut = dispatch(
  actions.actionRouteAdminLogOut
);
export const dispatchUpdateUserProfile = dispatch(
  actions.actionUpdateUserProfile
);
export const dispatchRemoveNotification = dispatch(actions.removeNotification);
export const dispatchPasswordRecovery = dispatch(actions.passwordRecovery);
export const dispatchResetPassword = dispatch(actions.resetPassword);
export const dispatchCreateSubscriptionSchedule = dispatch(
  actions.actionCreateSubscriptionSchedule
);
export const dispatchUpdateSubscriptionSchedule = dispatch(
  actions.actionUpdateSubscriptionSchedule
);
export const dispatchGetSubscription = dispatch(actions.actionGetSubscription);
export const dispatchGetCompanyUser = dispatch(actions.actionGetCompanyUser);
export const dispatchCreateCompanyUser = dispatch(
  actions.actionCreateCompanyUser
);
export const dispatchDeleteCompanyUser = dispatch(
  actions.actionDeleteCompanyUser
);
export const dispatchCreateBillingPortalSession = dispatch(
  actions.actionCreateBillingPortalSession
);
export const dispatchPostDemo = dispatch(actions.actionPostDemo);
export const dispatchGetCompanySds = dispatch(actions.actionGetCompanySds);
export const dispatchGetCompanySdses = dispatch(actions.actionGetCompanySdses);
export const dispatchGetCompanySdsesAsExcel = dispatch(
  actions.actionGetCompanySdsesAsExcel
);
export const dispatchAdminGetCompanySds = dispatch(
  actions.actionAdminGetCompanySds
);
export const dispatchGetAdminSdses = dispatch(actions.actionGetAdminSdses);
export const dispatchGetAdminAssistantLogsWithSds = dispatch(
  actions.actionGetAdminAssistantLogsWithSds
);
export const dispatchAdminGetAssistantLogCrossChecksWithSds = dispatch(
  actions.actionAdminGetAssistantLogCrossChecksWithSds
);
export const dispatchGetCompanySdsesCount = dispatch(
  actions.actionGetCompanySdsesCount
);
export const dispatchGetCompanySdsData = dispatch(
  actions.actionGetCompanySdsData
);
export const dispatchAdminGetCompanySdsData = dispatch(
  actions.actionAdminGetCompanySdsData
);
export const dispatchAdminGetCompanySdsAssortLogs = dispatch(
  actions.actionGetCompanySdsAssortLogs
);
export const dispatchCreateCompanySdses = dispatch(
  actions.actionCreateCompanySdses
);
export const dispatchDeleteCompanySdses = dispatch(
  actions.actionDeleteCompanySdses
);
export const dispatchUpdateCompanySds = dispatch(
  actions.actionUpdateCompanySds
);
export const dispatchAdminUpdateSds = dispatch(actions.actionAdminUpdateSds);
export const dispatchAdminUpdateCompanySds = dispatch(
  actions.actionAdminUpdateCompanySds
);
export const dispatchAdminUpdateSdsSection8 = dispatch(
  actions.actionAdminUpdateSdsSection8
);
export const dispatchAdminDeleteAssistantLogs = dispatch(
  actions.actionAdminDeleteAssistantLogs
);
export const dispatchAdminCreateAssistantLogsAssort = dispatch(
  actions.actionAdminCreateAssistantLogsAssort
);
export const dispatchAdminCreateAssistantLogsCannotAnalysis = dispatch(
  actions.actionAdminCreateAssistantLogsCannotAnalysis
);
export const dispatchAdminUpdateCompanySdsStatusId = dispatch(
  actions.actionAdminUpdateCompanySdsStatusId
);
export const dispatchAdminUpdateCompanySdsType = dispatch(
  actions.actionAdminUpdateCompanySdsType
);
export const dispatchUpdateAdminSdsWorkingStart = dispatch(
  actions.actionUpdateAdminSdsWorkingStart
);
export const dispatchUpdateAdminSdsWorkingEnd = dispatch(
  actions.actionUpdateAdminSdsWorkingEnd
);
export const dispatchUpdateAdminSdsCrossCheckingStart = dispatch(
  actions.actionUpdateAdminSdsCrossCheckingStart
);
export const dispatchUpdateAdminSdsCrossCheckingEnd = dispatch(
  actions.actionAdminUpdateAssistantLogCrossCheckEnd
);
export const dispatchAdminGetUsers = dispatch(actions.actionAdminGetUsers);
export const dispatchAdminCreateUser = dispatch(actions.actionAdminCreateUser);
export const dispatchAdminUpdateUser = dispatch(actions.actionAdminUpdateUser);
export const dispatchAdminDeleteUser = dispatch(actions.actionAdminDeleteUser);
export const dispatchAdminGetCompanies = dispatch(
  actions.actionAdminGetCompanies
);
export const dispatchGetGcsSignedUrl = dispatch(actions.actionGetGcsSignedUrl);
export const dispatchAdminCreateCompany = dispatch(
  actions.actionAdminCreateCompany
);
