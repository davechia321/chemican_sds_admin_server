import { api } from '@/api';
import router from '@/router';
import { getLocalToken, removeLocalToken, saveLocalToken } from '@/utils';
import { AxiosError } from 'axios';
import { getStoreAccessors } from 'typesafe-vuex';
import { ActionContext } from 'vuex';
import { State } from '../state';
import {
    CompanySubscriptionScheduleCreateRequestBody,
    CompanySubscriptionScheduleUpdateRequestBody,
} from '@/interfaces/api/company';
import { StripePaymentMethodResponseUnit } from '@/interfaces/api/stripe';
import {
    commitAddNotification,
    commitRemoveNotification,
    commitSetCompany,
    commitSetPaymentMethods,
    commitSetLoggedIn,
    commitSetLogInError,
    commitSetToken,
    commitSetUserProfile,
} from './mutations';
import { AppNotification, MainState } from './state';
import { PlanId } from '@/lib/enum';

type MainContext = ActionContext<MainState, State>;

export const actions = {
    async actionSignUp(
        context: MainContext,
        payload: {
            name: string,
            email: string,
            password: string,
            company_name: string,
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
                await dispatchGetCompany(context, {companyId: context.state.userProfile?.company_id ?? ""});
                await dispatchGetPaymentMethods(context, {customerId: context.state.company?.customer_id ?? ""});
                await dispatchRouteLoggedIn(context);
                commitAddNotification(context, { content: 'Logged in', color: 'success' });
            } else {
                await dispatchLogOut(context);
            }
        } catch (err) {
            commitSetLogInError(context, true);
            await dispatchLogOut(context);
        }
    },
    async actionLogIn(context: MainContext, payload: { username: string; password: string }) {
        try {
            const response = await api.logInGetToken(payload.username, payload.password);
            const token = response.data.access_token;
            if (token) {
                saveLocalToken(token);
                commitSetToken(context, token);
                commitSetLoggedIn(context, true);
                commitSetLogInError(context, false);
                await dispatchGetUserProfile(context);
                await dispatchGetCompany(context, {companyId: context.state.userProfile?.company_id ?? ""});
                await dispatchGetPaymentMethods(context, {customerId: context.state.company?.customer_id ?? ""});
                await dispatchRouteLoggedIn(context);
                commitAddNotification(context, { content: 'Logged in', color: 'success' });
            } else {
                await dispatchLogOut(context);
            }
        } catch (err) {
            commitSetLogInError(context, true);
            await dispatchLogOut(context);
        }
    },
    async actionGetCompany(context: MainContext, payload: { companyId: string }) {
        try {
            const response = await api.getCompany(context.state.token, payload.companyId);
            if (response.data) {
                commitSetCompany(context, {
                    name: response.data.name,
                    uuid: response.data.uuid,
                    plan_id: response.data.plan_id,
                    customer_id: response.data.customer_id,
                    subscription_id: response.data.subscription_id,
                    next_paid_at: response.data.next_paid_at,
                    renewed_at: response.data.renewed_at,
                });
            }
        } catch (error) {
            await dispatchCheckApiError(context, error);
        }
    },
    async actionDeleteCompany(context: MainContext, payload: { companyId: string }) {
        try {
            const response = await api.deleteCompany(context.state.token, payload.companyId);
            if (response.data) {
                await dispatchLogOut(context);
            }
        } catch (error) {
            await dispatchCheckApiError(context, error);
        }
    },
    async actionGetUserProfile(context: MainContext) {
        try {
            const response = await api.getMe(context.state.token);
            if (response.data) {
                commitSetUserProfile(context, {
                    id: response.data.id,
                    name: response.data.name,
                    email: response.data.email,
                    company_id: response.data.company_id,
                    is_active: response.data.is_active,
                    is_superuser: response.data.is_superuser,
                });
            }
        } catch (error) {
            await dispatchCheckApiError(context, error);
        }
    },
    async actionUpdateUserProfile(context: MainContext, payload) {
        try {
            const loadingNotification = { content: 'saving', showProgress: true };
            commitAddNotification(context, loadingNotification);
            const response = (await Promise.all([
                api.updateMe(context.state.token, payload),
                await new Promise((resolve, reject) => setTimeout(() => resolve(), 500)),
            ]))[0];
            commitSetUserProfile(context, {
                id: response.data.id,
                name: response.data.name,
                email: response.data.email,
                company_id: response.data.company_id,
                is_active: response.data.is_active,
                is_superuser: response.data.is_superuser,
            });
            commitRemoveNotification(context, loadingNotification);
            commitAddNotification(context, { content: 'Profile successfully updated', color: 'success' });
        } catch (error) {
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
                    commitSetLoggedIn(context, true);
                    commitSetUserProfile(context, {
                        id: response.data.id,
                        name: response.data.name,
                        email: response.data.email,
                        company_id: response.data.company_id,
                        is_active: response.data.is_active,
                        is_superuser: response.data.is_superuser,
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
        commitSetUserProfile(context, {
            id: 0,
            name: '',
            email: '',
            company_id: '',
            is_active: false,
            is_superuser: false,
        });
        commitSetCompany(context, {
            name: '',
            uuid: '',
            plan_id: PlanId.NOT_SUBSCRIBED,
            customer_id: '',
            subscription_id: '',
            next_paid_at: null,
            renewed_at: null,
        });
    },
    async actionLogOut(context: MainContext) {
        await dispatchRemoveLogIn(context);
        await dispatchRouteLogOut(context);
    },
    async actionUserLogOut(context: MainContext) {
        await dispatchLogOut(context);
        commitAddNotification(context, { content: 'Logged out', color: 'success' });
    },
    actionRouteLogOut(context: MainContext) {
        if (router.currentRoute.path !== '/login') {
            router.push('/login');
        }
    },
    async actionCheckApiError(context: MainContext, payload: AxiosError) {
        if (payload.response!.status === 401) {
            await dispatchLogOut(context);
        }
    },
    actionRouteLoggedIn(context: MainContext) {
        if (
            router.currentRoute.path === '/login' ||
            router.currentRoute.path === '/signup' ||
            router.currentRoute.path === '/'
        ) {
            router.push('/main/dashboard');
        }
    },
    async removeNotification(context: MainContext, payload: { notification: AppNotification, timeout: number }) {
        return new Promise((resolve, reject) => {
            setTimeout(() => {
                commitRemoveNotification(context, payload.notification);
                resolve(true);
            }, payload.timeout);
        });
    },
    async passwordRecovery(context: MainContext, payload: { username: string }) {
        const loadingNotification = { content: 'Sending password recovery email', showProgress: true };
        try {
            commitAddNotification(context, loadingNotification);
            const response = (await Promise.all([
                api.passwordRecovery(payload.username),
                await new Promise((resolve, reject) => setTimeout(() => resolve(), 500)),
            ]))[0];
            commitRemoveNotification(context, loadingNotification);
            commitAddNotification(context, { content: 'Password recovery email sent', color: 'success' });
            await dispatchLogOut(context);
        } catch (error) {
            commitRemoveNotification(context, loadingNotification);
            commitAddNotification(context, { color: 'error', content: 'Incorrect username' });
        }
    },
    async resetPassword(context: MainContext, payload: { password: string, token: string }) {
        const loadingNotification = { content: 'Resetting password', showProgress: true };
        try {
            commitAddNotification(context, loadingNotification);
            const response = (await Promise.all([
                api.resetPassword(payload.password, payload.token),
                await new Promise((resolve, reject) => setTimeout(() => resolve(), 500)),
            ]))[0];
            commitRemoveNotification(context, loadingNotification);
            commitAddNotification(context, { content: 'Password successfully reset', color: 'success' });
            await dispatchLogOut(context);
        } catch (error) {
            commitRemoveNotification(context, loadingNotification);
            commitAddNotification(context, { color: 'error', content: 'Error resetting password' });
        }
    },
    async actionGetPaymentMethods(context: MainContext, payload: { customerId: string }) {
        try {
            const response = await api.getPaymentMethods(context.state.token, payload.customerId);
            if (response.data as Array<StripePaymentMethodResponseUnit>) {
                commitSetPaymentMethods(context, [...response.data.data]);
            }
        } catch (error) {
            await dispatchCheckApiError(context, error);
        }
    },
    async actionGetSubscription(context: MainContext, companyId: string ) {
        try {
            const response = await api.getSubscription(context.state.token, companyId);
            if (response.data) {
                console.log(response.data);
            }
        } catch (error) {
            await dispatchCheckApiError(context, error);
        }
    },
    async actionCreateSubscriptionSchedule(
        context: MainContext,
        payload: {
            companyId: string,
            payload: CompanySubscriptionScheduleCreateRequestBody
        }
    ) {
        try {
            const loadingNotification = { content: 'サブスクリプション作成中', showProgress: true };
            commitAddNotification(context, loadingNotification);
            const response = (await Promise.all([
                api.createSubscriptionSchedule(
                    context.state.token,
                    payload.payload,
                    payload.companyId
                ),
                await new Promise((resolve, reject) => setTimeout(() => resolve(), 500)),

            ]))[0];
            commitRemoveNotification(context, loadingNotification);
            commitAddNotification(context, { content: 'セッション作成完了', color: 'success' });
        } catch (error) {
            await dispatchCheckApiError(context, error);
        }
    },
    async actionUpdateSubscriptionSchedule(
        context: MainContext,
        payload: {
            payload: CompanySubscriptionScheduleUpdateRequestBody
            companyId: string,
        }
    ) {
        try {
            const loadingNotification = { content: 'サブスクリプション作成中', showProgress: true };
            commitAddNotification(context, loadingNotification);
            const response = (await Promise.all([
                api.updateSubscriptionSchedule(
                    context.state.token,
                    payload.payload,
                    payload.companyId,
                ),
                await new Promise((resolve, reject) => setTimeout(() => resolve(), 500)),

            ]))[0];
            commitRemoveNotification(context, loadingNotification);
            commitAddNotification(context, { content: 'セッション作成完了', color: 'success' });
        } catch (error) {
            await dispatchCheckApiError(context, error);
        }
    },
};

const { dispatch } = getStoreAccessors<MainState | any, State>('');

export const dispatchCheckApiError = dispatch(actions.actionCheckApiError);
export const dispatchCheckLoggedIn = dispatch(actions.actionCheckLoggedIn);
export const dispatchGetCompany = dispatch(actions.actionGetCompany);
export const dispatchDeleteCompany = dispatch(actions.actionDeleteCompany);
export const dispatchGetPaymentMethods = dispatch(actions.actionGetPaymentMethods);
export const dispatchGetUserProfile = dispatch(actions.actionGetUserProfile);
export const dispatchSignUp = dispatch(actions.actionSignUp);
export const dispatchLogIn = dispatch(actions.actionLogIn);
export const dispatchLogOut = dispatch(actions.actionLogOut);
export const dispatchUserLogOut = dispatch(actions.actionUserLogOut);
export const dispatchRemoveLogIn = dispatch(actions.actionRemoveLogIn);
export const dispatchRouteLoggedIn = dispatch(actions.actionRouteLoggedIn);
export const dispatchRouteLogOut = dispatch(actions.actionRouteLogOut);
export const dispatchUpdateUserProfile = dispatch(actions.actionUpdateUserProfile);
export const dispatchRemoveNotification = dispatch(actions.removeNotification);
export const dispatchPasswordRecovery = dispatch(actions.passwordRecovery);
export const dispatchResetPassword = dispatch(actions.resetPassword);
export const dispatchCreateSubscriptionSchedule = dispatch(actions.actionCreateSubscriptionSchedule);
export const dispatchUpdateSubscriptionSchedule = dispatch(actions.actionUpdateSubscriptionSchedule);
export const dispatchGetSubscription = dispatch(actions.actionGetSubscription);
