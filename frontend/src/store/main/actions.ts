import { api } from '@/api';
import {
  CompanySubscriptionScheduleCreateRequestBody,
  CompanySubscriptionScheduleUpdateRequestBody,
  CompanyUpdateRequestBody,
  CompanyUpdateRequestParams,
  CompanyUserCreateRequestBody,
  CreateBillingPortalSessionRequestBody,
  CreateCompanyFileRequestBody,
  DeleteCompanyFilesRequestBody,
  UpdateAdminCompanyFileRequestBody,
  UpdateCompanyFileRequestBody,
} from '@/interfaces/api/company';
import { DemoRequestBody } from '@/interfaces/api/file';
import {
  InquiryRequestBody,
  QuotationRequestBody,
} from '@/interfaces/api/info';
import { StripePaymentMethodResponseUnit } from '@/interfaces/api/stripe';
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
      const response = await api.inquiry(payload.payload);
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
      const response = await api.quotation(payload.payload);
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
      await api.signUp(payload);
      const response = await api.logInGetToken(payload.email, payload.password);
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
          customerId: context.state.company?.customer_id ?? '',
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
      const response = await api.logInGetToken(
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
          customerId: context.state.company?.customer_id ?? '',
        });
        await dispatchRouteLoggedIn(context);
        commitAddNotification(context, {
          content: 'Logged in',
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
      const response = await api.adminLogInGetToken(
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
          customerId: context.state.company?.customer_id ?? '',
        });
        await dispatchRouteAdminLoggedIn(context);
        commitAddNotification(context, {
          content: 'Logged in',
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
      const response = await api.getCompany(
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
      const response = await api.updateCompany(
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
      const response = await api.deleteCompany(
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
      const response = await api.getMe(context.state.token);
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
          api.updateMe(context.state.token, payload),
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
        content: 'Profile successfully updated',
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
          const response = await api.getMe(token);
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
            customerId: context.state.company?.customer_id ?? '',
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
    commitAddNotification(context, { content: 'Logged out', color: 'success' });
  },
  actionRouteLogOut(context: MainContext) {
    router.push({ name: 'login' });
  },
  actionRouteAdminLogOut(context: MainContext) {
    router.push({ name: 'admin-login' });
  },
  async actionCheckApiError(context: MainContext, payload: AxiosError) {
    if (payload.response!.status === 401) {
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
      await api.passwordRecovery(payload.username);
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
      content: 'Resetting password',
      showProgress: true,
    };
    try {
      commitAddNotification(context, loadingNotification);
      const response = (
        await Promise.all([
          api.resetPassword(payload.password, payload.token),
          await new Promise((resolve, reject) =>
            // @ts-ignore
            setTimeout(() => resolve(), 500)
          ),
        ])
      )[0];
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        content: 'Password successfully reset',
        color: 'success',
      });
      await dispatchLogOut(context);
    } catch (error) {
      commitRemoveNotification(context, loadingNotification);
      commitAddNotification(context, {
        color: 'error',
        content: 'Error resetting password',
      });
    }
  },
  async actionGetPaymentMethods(
    context: MainContext,
    payload: { customerId: string }
  ) {
    try {
      const response = await api.getPaymentMethods(
        context.state.token,
        payload.customerId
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
      const response = await api.getSubscription(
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
          api.createSubscriptionSchedule(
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
          api.updateSubscriptionSchedule(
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
      return await api.getCompanyUser(context.state.token, payload.companyId);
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
      const response = await api.createCompanyUser(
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
      const response = await api.deleteCompanyUser(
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
      const response = await api.createBillingPortalSession(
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
      const response = await api.postDemo(payload.payload);
      if (response) {
        return response;
      }
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetCompanyFiles(
    context: MainContext,
    payload: {
      companyId: string;
      statusIdList?: Array<number>;
    }
  ) {
    try {
      const response = await api.getCompanyFiles(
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

  async actionAdminGetCompanyFiles(
    context: MainContext,
    payload: {
      statusIdList?: Array<number>;
    }
  ) {
    try {
      const response = await api.getAdminCompanyFiles(
        context.state.token,
        payload.statusIdList
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionGetCompanyFilesCount(
    context: MainContext,
    payload: {
      companyId: string;
      statusIdList?: Array<number>;
    }
  ) {
    try {
      const response = await api.getCompanyFilesCount(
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

  async actionGetCompanyFileData(
    context: MainContext,
    payload: {
      companyId: string;
      fileUuid: string;
    }
  ) {
    try {
      const response = await api.getCompanyFileData(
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

  async actionAdminGetCompanyFile(
    context: MainContext,
    payload: {
      fileUuid: string;
    }
  ) {
    try {
      const response = await api.getAdminCompanyFile(
        context.state.token,
        payload.fileUuid
      );

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
    }
  },

  async actionAdminGetCompanyFileData(
    context: MainContext,
    payload: {
      companyId: string;
      fileUuid: string;
    }
  ) {
    try {
      const response = await api.getAdminCompanyFileData(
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

  async actionCreateCompanyFiles(
    context: MainContext,
    payload: {
      companyId: string;
      form: CreateCompanyFileRequestBody;
    }
  ) {
    try {
      const response = await api.createFiles(
        context.state.token,
        payload.companyId,
        payload.form
      );
      commitAddNotification(context, {
        content:
          'SDSファイルを受け付けました。結果が表示されるまで少々お待ちください。',
        color: 'success',
      });

      return response;
    } catch (error) {
      // @ts-ignore
      await dispatchCheckApiError(context, error);
      commitAddNotification(context, {
        content:
          'アップロードに失敗しました。アップロードの上限数が契約プラン上限数を超えていないかご確認ください。',
        color: 'error',
      });
    }
  },

  async actionDeleteCompanyFiles(
    context: MainContext,
    payload: {
      companyId: string;
      form: DeleteCompanyFilesRequestBody;
    }
  ) {
    try {
      const response = await api.deleteCompanyFiles(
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
        content:
          '処理に失敗しました。ページを更新して、再度実行をお願いいたします。',
        color: 'error',
      });
    }
  },

  async actionUpdateCompanyFile(
    context: MainContext,
    payload: {
      companyId: string;
      fileId: string;
      form: UpdateCompanyFileRequestBody;
    }
  ) {
    try {
      const response = await api.updateCompanyFile(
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

  async actionAdminUpdateCompanyFile(
    context: MainContext,
    payload: {
      fileUuid: string;
      form: UpdateAdminCompanyFileRequestBody;
    }
  ) {
    try {
      const response = await api.updateAdminCompanyFile(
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
          'アップロードに失敗しました。アップロード内容に間違いがないかご確認ください。',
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
export const dispatchGetCompanyFiles = dispatch(actions.actionGetCompanyFiles);
export const dispatchAdminGetCompanyFile = dispatch(
  actions.actionAdminGetCompanyFile
);
export const dispatchAdminGetCompanyFiles = dispatch(
  actions.actionAdminGetCompanyFiles
);
export const dispatchGetCompanyFilesCount = dispatch(
  actions.actionGetCompanyFilesCount
);
export const dispatchGetCompanyFileData = dispatch(
  actions.actionGetCompanyFileData
);
export const dispatchAdminGetCompanyFileData = dispatch(
  actions.actionAdminGetCompanyFileData
);
export const dispatchCreateCompanyFiles = dispatch(
  actions.actionCreateCompanyFiles
);
export const dispatchDeleteCompanyFiles = dispatch(
  actions.actionDeleteCompanyFiles
);
export const dispatchUpdateCompanyFile = dispatch(
  actions.actionUpdateCompanyFile
);
export const dispatchAdminUpdateCompanyFile = dispatch(
  actions.actionAdminUpdateCompanyFile
);
