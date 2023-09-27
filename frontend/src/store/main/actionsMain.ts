import {
  CompanySubscriptionScheduleCreateRequestBody,
  CompanySubscriptionScheduleUpdateRequestBody,
  CompanyUpdateRequestBody,
  CompanyUpdateRequestParams,
  CompanyUserCreateRequestBody,
  CompanyWhitelistIpCreateRequestBody,
  CreateBillingPortalSessionRequestBody,
  CreateCompanySdsRequestUnit,
  DeleteCompanySdsesRequestBody,
  UpdateCompanySdsRequestBody,
} from '@/interfaces/api/general/company';
import {
  InquiryRequestBody,
  QuotationRequestBody,
} from '@/interfaces/api/general/info';
import { DemoRequestBody } from '@/interfaces/api/general/sds';
import { StripePaymentMethodResponseUnit } from '@/interfaces/api/general/stripe';
import { generalApi } from '@/lib/api/general';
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
  commitSetLogInError,
  commitSetLoggedIn,
  commitSetPaymentMethods,
  commitSetToken,
  commitSetUserProfile,
} from './mutations';
import { AppNotification, MainState } from './state';

type MainContext = ActionContext<MainState, State>;

export const actionsMain = {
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
      throw error;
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
      throw error;
    }
  },
  async actionSignUp(
    context: MainContext,
    payload: {
      first_name: string;
      last_name: string;
      middle_name: string;
      email: string;
      password: string;
      company_name: string;
      department: string;
      position: string;
      phone: string;
    }
  ) {
    try {
      await generalApi.signUp(payload);
      commitAddNotification(context, {
        content:
          '入力されたメールアドレスにアカウント登録完了用のメールを送信しました。メールボックスをご確認いただき、24時間以内にアカウント登録完了をお願いいたします。',
        color: 'success',
      });
      await dispatchLogOut(context);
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
        // 2023/04/21 一旦コメントアウト
        /* await dispatchGetPaymentMethods(context, {
          companyId: context.state.userProfile?.company_id ?? '',
        }); */
        await dispatchRouteLoggedIn(context);
        commitAddNotification(context, {
          content: 'ログインに成功しました。引き続きケミカンをご利用ください。',
          color: 'success',
        });
      } else {
        await dispatchLogOut(context);
      }
    } catch (err) {
      commitAddNotification(context, {
        content: err?.response?.data?.detail,
        color: 'error',
      });
      commitSetLogInError(context, true);
      await dispatchLogOut(context);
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
    }
  },
  async actionGetUserProfile(context: MainContext) {
    try {
      const response = await generalApi.getMe(context.state.token);
      if (response.data) {
        commitSetUserProfile(context, {
          uuid: response.data.uuid,
          first_name: response.data.first_name,
          last_name: response.data.last_name,
          middle_name: response.data.middle_name,
          email: response.data.email,
          phone: response.data.phone,
          department: response.data.department,
          position: response.data.position,
          company_id: response.data.company_id,
          is_active: response.data.is_active,
          role_id: response.data.role_id,
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
        first_name: response.data.first_name,
        last_name: response.data.last_name,
        middle_name: response.data.middle_name,
        email: response.data.email,
        phone: response.data.phone,
        department: response.data.department,
        position: response.data.position,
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
            first_name: response.data.first_name,
            last_name: response.data.last_name,
            middle_name: response.data.middle_name,
            email: response.data.email,
            phone: response.data.phone,
            department: response.data.department,
            position: response.data.position,
            company_id: response.data.company_id,
            is_active: response.data.is_active,
            role_id: response.data.role_id,
          });
          await dispatchGetCompany(context, {
            companyId: context.state.userProfile?.company_id ?? '',
          });
          // 2023/04/21 一旦コメントアウト
          /* await dispatchGetPaymentMethods(context, {
            companyId: context.state.userProfile?.company_id ?? '',
          }); */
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
  async actionLogOut(context: MainContext) {
    await dispatchRemoveLogIn(context);
    await dispatchRouteLogOut(context);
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
  async actionCheckApiError(context: MainContext, payload: AxiosError) {
    if (payload.response!.status === 401) {
      commitAddNotification(context, {
        content: 'トークンの有効期限が切れました再度ログインしてください。',
        color: 'error',
      });
      await dispatchLogOut(context);
    } else if (payload.response!.status === 403) {
      commitAddNotification(context, {
        content: '権限がありません。' + payload.response!.data.detail,
        color: 'error',
      });
    } else if (payload.response!.status === 400) {
      let errorMessage = '';

      if (payload.config.method === 'get') {
        errorMessage = 'データ取得エラーです。';
      } else {
        errorMessage = '入力内容に誤りがあります。';
      }

      commitAddNotification(context, {
        content: errorMessage + payload.response!.data.detail,
        color: 'error',
      });
    } else if (payload.response!.status === 404) {
      commitAddNotification(context, {
        content:
          'リソースが見つかりませんでした。' + payload.response!.data.detail,
        color: 'error',
      });
    } else if (payload.response!.status === 415) {
      commitAddNotification(context, {
        content: 'ファイル形式が不正です。' + payload.response!.data.detail,
        color: 'error',
      });
    } else if (payload.response!.status === 500) {
      commitAddNotification(context, {
        content: 'サーバーエラーです。' + payload.response!.data.detail,
        color: 'error',
      });
    } else {
      commitAddNotification(context, {
        content: '不明なエラーです。' + payload.response!.data.detail,
        color: 'error',
      });
    }
  },
  actionRouteLoggedIn(context: MainContext) {
    if (
      router.currentRoute.path === '/login' ||
      router.currentRoute.path === '/signup'
    ) {

      const redirect = router.currentRoute.query.redirect
      if (typeof redirect === 'string' && redirect.startsWith('/')) {
        router.push({ path: redirect })
      } else {
        router.push({ name: 'sdsUpload' })
      }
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
      throw error;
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
  async actionActivateUser(context: MainContext, payload: { token: string }) {
    const notificationActivating = {
      content: 'アカウント登録完了しています。',
      showProgress: true,
    };
    const notificationActivated = {
      content: 'アカウント登録完了が完了しました。ログインをお願いいたします。',
      showProgress: false,
    };
    try {
      commitAddNotification(context, notificationActivating);
      await generalApi.activateUser(payload);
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
  async actionRegenerateActivationMail(
    context: MainContext,
    payload: { email: string }
  ) {
    const notificationActivating = {
      content: 'アカウント登録完了メールを送信しています。',
      showProgress: true,
    };
    const notificationActivated = {
      content:
        'アカウント登録完了メールの送信が完了しました。24時間以内にアカウントをアカウント登録完了をしてください。',
      showProgress: false,
    };
    try {
      console.log(payload);
      commitAddNotification(context, notificationActivating);
      await generalApi.regenerateActivationMail({ email: payload.email });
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      throw error;
    }
  },

  async actionGetCompanyWhitelistIp(
    context: MainContext,
    payload: {
      companyId: string;
    }
  ) {
    try {
      return await generalApi.getCompanyWhitelistIp(
        context.state.token,
        payload.companyId
      );
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
    }
  },

  async actionGetClientIp(context: MainContext, payload: {}) {
    try {
      return await generalApi.getClientIp(context.state.token);
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      throw error;
    }
  },

  async actionCreateCompanyWhitelistIp(
    context: MainContext,
    payload: {
      payload: CompanyWhitelistIpCreateRequestBody;
      companyId: string;
    }
  ) {
    try {
      const response = await generalApi.createCompanyWhitelistIp(
        context.state.token,
        payload.companyId,
        payload.payload
      );
      if (response) {
        commitAddNotification(context, {
          content: 'IPアドレスを追加しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
    }
  },

  async actionDeleteCompanyWhitelistIp(
    context: MainContext,
    payload: {
      companyId: string;
      ip_address: string;
    }
  ) {
    try {
      const response = await generalApi.deleteCompanyWhitelistIp(
        context.state.token,
        payload.companyId,
        payload.ip_address
      );
      if (response) {
        commitAddNotification(context, {
          content: 'IPアドレスを削除しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      const response = await generalApi.getCompanySdsesExport(
        context.state.token,
        payload.companyId,
        payload.statusIdList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
    }
  },

  async actionGetCompanySdsPdf(
    context: MainContext,
    payload: {
      companyId: string;
      fileUuid: string;
    }
  ) {
    try {
      const response = await generalApi.getCompanySdsPdf(
        context.state.token,
        payload.companyId,
        payload.fileUuid
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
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
      // @ts-ignore
      if (error?.response?.status === 403) {
        await dispatchLogOut(context);
      }
      throw error;
    }
  },

  async actionGetDynamicList(
    context: MainContext,
    payload: {
      dynamicListId: number;
    }
  ) {
    try {
      return await generalApi.getDynamicList(
        context.state.token,
        payload.dynamicListId
      );
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetDynamicLists(
    context: MainContext,
    payload: {
      page: number;
      limit: number;
    }
  ) {
    try {
      return await generalApi.getDynamicLists(
        context.state.token,
        payload.page,
        payload.limit
      );
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetDynamicListResults(
    context: MainContext,
    payload: {
      dynamicListId: number;
    }
  ) {
    try {
      return await generalApi.getDynamicListResults(
        context.state.token,
        payload.dynamicListId
      );
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetExportDynamicListResults(
    context: MainContext,
    payload: {
      dynamicListId: number;
    }
  ) {
    try {
      return await generalApi.getExportDynamicListResults(
        context.state.token,
        payload.dynamicListId
      );
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
  async actionRequestDynamicList(
    context: MainContext,
    payload: {
      companyName: string;
      description: string;
    }
  ) {
    try {
      const data = {
        company_name: payload.companyName,
        description: payload.description,
      };
      const response = await generalApi.requestDynamicList(
        context.state.token,
        data
      );
      if (response) {
        commitAddNotification(context, {
          content: 'リスト作成を依頼しました',
          color: 'success',
        });
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },
};
const { dispatch } = getStoreAccessors<MainState | any, State>('');

export const dispatchPostInquiry = dispatch(actionsMain.actionPostInquiry);
export const dispatchPostQuotation = dispatch(actionsMain.actionPostQuoation);
export const dispatchCheckApiError = dispatch(actionsMain.actionCheckApiError);
export const dispatchCheckLoggedIn = dispatch(actionsMain.actionCheckLoggedIn);
export const dispatchGetCompany = dispatch(actionsMain.actionGetCompany);
export const dispatchUpdateCompany = dispatch(actionsMain.actionUpdateCompany);
export const dispatchDeleteCompany = dispatch(actionsMain.actionDeleteCompany);
export const dispatchGetPaymentMethods = dispatch(
  actionsMain.actionGetPaymentMethods
);
export const dispatchGetUserProfile = dispatch(
  actionsMain.actionGetUserProfile
);
export const dispatchSignUp = dispatch(actionsMain.actionSignUp);
export const dispatchLogIn = dispatch(actionsMain.actionLogIn);
export const dispatchLogOut = dispatch(actionsMain.actionLogOut);
export const dispatchRegenerateActivationMail = dispatch(
  actionsMain.actionRegenerateActivationMail
);
export const dispatchUserLogOut = dispatch(actionsMain.actionUserLogOut);
export const dispatchRemoveLogIn = dispatch(actionsMain.actionRemoveLogIn);
export const dispatchRouteLoggedIn = dispatch(actionsMain.actionRouteLoggedIn);
export const dispatchRouteLogOut = dispatch(actionsMain.actionRouteLogOut);
export const dispatchUpdateUserProfile = dispatch(
  actionsMain.actionUpdateUserProfile
);
export const dispatchRemoveNotification = dispatch(
  actionsMain.removeNotification
);
export const dispatchPasswordRecovery = dispatch(actionsMain.passwordRecovery);
export const dispatchResetPassword = dispatch(actionsMain.resetPassword);
export const dispatchActivateUser = dispatch(actionsMain.actionActivateUser);
export const dispatchCreateSubscriptionSchedule = dispatch(
  actionsMain.actionCreateSubscriptionSchedule
);
export const dispatchUpdateSubscriptionSchedule = dispatch(
  actionsMain.actionUpdateSubscriptionSchedule
);
export const dispatchGetSubscription = dispatch(
  actionsMain.actionGetSubscription
);
export const dispatchGetCompanyUser = dispatch(
  actionsMain.actionGetCompanyUser
);
export const dispatchCreateCompanyUser = dispatch(
  actionsMain.actionCreateCompanyUser
);
export const dispatchDeleteCompanyUser = dispatch(
  actionsMain.actionDeleteCompanyUser
);
export const dispatchCreateBillingPortalSession = dispatch(
  actionsMain.actionCreateBillingPortalSession
);
export const dispatchPostDemo = dispatch(actionsMain.actionPostDemo);
export const dispatchGetCompanySds = dispatch(actionsMain.actionGetCompanySds);
export const dispatchGetCompanySdses = dispatch(
  actionsMain.actionGetCompanySdses
);
export const dispatchGetCompanySdsesAsExcel = dispatch(
  actionsMain.actionGetCompanySdsesAsExcel
);
export const dispatchGetCompanySdsesCount = dispatch(
  actionsMain.actionGetCompanySdsesCount
);
export const dispatchGetCompanySdsPdf = dispatch(
  actionsMain.actionGetCompanySdsPdf
);
export const dispatchCreateCompanySdses = dispatch(
  actionsMain.actionCreateCompanySdses
);
export const dispatchDeleteCompanySdses = dispatch(
  actionsMain.actionDeleteCompanySdses
);
export const dispatchUpdateCompanySds = dispatch(
  actionsMain.actionUpdateCompanySds
);
export const dispatchGetCompanyWhitelistIp = dispatch(
  actionsMain.actionGetCompanyWhitelistIp
);
export const dispatchCreateCompanyWhitelistIp = dispatch(
  actionsMain.actionCreateCompanyWhitelistIp
);
export const dispatchDeleteCompanyWhitelistIp = dispatch(
  actionsMain.actionDeleteCompanyWhitelistIp
);
export const dispatchGetGcsSignedUrl = dispatch(
  actionsMain.actionGetGcsSignedUrl
);
export const dispatchGetClientIp = dispatch(actionsMain.actionGetClientIp);
export const dispatchGetDynamicList = dispatch(
  actionsMain.actionGetDynamicList
);
export const dispatchGetDynamicLists = dispatch(
  actionsMain.actionGetDynamicLists
);
export const dispatchGetDynamicListResults = dispatch(
  actionsMain.actionGetDynamicListResults
);
export const dispatchGetExportDynamicListResults = dispatch(
  actionsMain.actionGetExportDynamicListResults
);
export const dispatchRequestDynamicList = dispatch(
  actionsMain.actionRequestDynamicList
);
